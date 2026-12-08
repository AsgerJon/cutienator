"""
QCRhiCachedPathDrawArgs binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiCachedPathDrawArgs to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class QCRhiCachedPathDrawArgs(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiCachedPathDrawArgs: a plain Python object
  standing in front of one C++ QCRhiCachedPathDrawArgs.

  C++ hands a QCRhiCachedPathDrawArgs around as a copy, so every C++
  QCRhiCachedPathDrawArgs behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCRhiCachedPathDrawArgs yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QCRhiCachedPathDrawArgs that Python can read are attributes, 4 in all:
  'canvasPath', 'pathGroup', 'pathTransform', 'updateData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRhiCachedPathDrawArgs::~QCRhiCachedPathDrawArgs()': the
    destructor: Python removes its C++ QCRhiCachedPathDrawArgs by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QCRhiCachedPathDrawArgs is created at the first use, not by
    'QCRhiCachedPathDrawArgs(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCRhiCachedPathDrawArgs back gives a copy the ritual
    made for Python, in a new cute QCRhiCachedPathDrawArgs.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiCachedPathDrawArgs'

  #  Qt's '~QCRhiCachedPathDrawArgs()'. Naming it makes this a value class:
  #  Python owns every C++ QCRhiCachedPathDrawArgs behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QCRhiCachedPathDrawArgsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiCachedPathDrawArgs, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  canvasPath = Field()
  pathGroup = Field()
  pathTransform = Field()
  updateData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @canvasPath.GET
  def _getCanvasPath(self) -> Optional[QCanvasPath]:
    """
    Reads Qt's data member 'QCanvasPath *
    QCRhiCachedPathDrawArgs::canvasPath'.
    """
    #  reads the data member QCanvasPath *
    #      QCRhiCachedPathDrawArgs::canvasPath
    address = self.uglySide.call(
        'ritual_get_23QCRhiCachedPathDrawArgs10canvasPath',
    )
    from . import QCanvasPath
    return QCanvasPath._cuteAt(address)

  @pathGroup.GET
  def _getPathGroup(self) -> int:
    """
    Reads Qt's data member 'int QCRhiCachedPathDrawArgs::pathGroup'.
    """
    #  reads the data member int QCRhiCachedPathDrawArgs::pathGroup
    return self.uglySide.call(
        'ritual_get_23QCRhiCachedPathDrawArgs9pathGroup',
    )

  @pathTransform.GET
  def _getPathTransform(self) -> QTransform:
    """
    Reads Qt's data member 'const QTransform &
    QCRhiCachedPathDrawArgs::pathTransform'.
    """
    #  reads the data member const QTransform &
    #      QCRhiCachedPathDrawArgs::pathTransform
    address = self.uglySide.call(
        'ritual_get_23QCRhiCachedPathDrawArgs13pathTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  @updateData.GET
  def _getUpdateData(self) -> Optional[QCRhiUncachedPathDrawArgs]:
    """
    Reads Qt's data member 'std::optional<QCRhiUncachedPathDrawArgs>
    QCRhiCachedPathDrawArgs::updateData'.
    """
    #  reads the data member std::optional<QCRhiUncachedPathDrawArgs>
    #      QCRhiCachedPathDrawArgs::updateData
    address = self.uglySide.call(
        'ritual_get_23QCRhiCachedPathDrawArgs10updateData',
    )
    if address is None:
      return None
    from . import QCRhiUncachedPathDrawArgs
    return QCRhiUncachedPathDrawArgs._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @canvasPath.SET
  def _setCanvasPath(self, value: QCanvasPath) -> None:
    """
    Writes Qt's data member 'QCanvasPath *
    QCRhiCachedPathDrawArgs::canvasPath'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCanvasPath
    if not isinstance(value, (QCanvasPath, NoneType)):
      raise TypeException('canvasPath', value, QCanvasPath, NoneType)
    #  writes the data member QCanvasPath *
    #      QCRhiCachedPathDrawArgs::canvasPath
    self.uglySide.call(
        'ritual_set_23QCRhiCachedPathDrawArgs10canvasPath',
        self._addressOf(value),
    )

  @pathGroup.SET
  def _setPathGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRhiCachedPathDrawArgs::pathGroup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathGroup', value, int)
    #  writes the data member int QCRhiCachedPathDrawArgs::pathGroup
    self.uglySide.call(
        'ritual_set_23QCRhiCachedPathDrawArgs9pathGroup', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCRhiCachedPathDrawArgs:
    """
    Gives a new QCRhiCachedPathDrawArgs made by Qt's copy constructor: a C++
    QCRhiCachedPathDrawArgs of its own, which Python owns, holding what this
    one holds.
    """
    return QCRhiCachedPathDrawArgs(self)

  def __deepcopy__(self, memo: dict) -> QCRhiCachedPathDrawArgs:
    """As '__copy__': C++ copies a QCRhiCachedPathDrawArgs whole."""
    return QCRhiCachedPathDrawArgs(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QCRhiCachedPathDrawArgs) -> None:
    """
    Notes what was given, for Qt's
    'QCRhiCachedPathDrawArgs::QCRhiCachedPathDrawArgs(const
    QCRhiCachedPathDrawArgs &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicachedpathdrawargs.html

    Parameters
    ----------

    other : QCRhiCachedPathDrawArgs
      Passed on as a value: Qt reads the C++ QCRhiCachedPathDrawArgs, which
      stays Python's own.
    """
    #  QCRhiCachedPathDrawArgs::QCRhiCachedPathDrawArgs(const
    #      QCRhiCachedPathDrawArgs &other)
    self._noteCreation(QCRhiCachedPathDrawArgs, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN23QCRhiCachedPathDrawArgsC1ERKS_',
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
