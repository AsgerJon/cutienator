"""
QSSGDefaultMaterialPreparationResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGDefaultMaterialPreparationResult to be private: it declares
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


class QSSGDefaultMaterialPreparationResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGDefaultMaterialPreparationResult: a plain Python
  object standing in front of one C++ QSSGDefaultMaterialPreparationResult.

  C++ hands a QSSGDefaultMaterialPreparationResult around as a copy, so every
  C++ QSSGDefaultMaterialPreparationResult behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSSGDefaultMaterialPreparationResult yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGDefaultMaterialPreparationResult that Python can read are attributes, 4
  in all: 'firstImage', 'opacity', 'renderableFlags', 'dirty'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGDefaultMaterialPreparationResult::
    QSSGDefaultMaterialPreparationResult(QSSGShaderDefaultMaterialKey
    inMaterialKey)': takes a type Python has no way to hand over yet.
  - Qt's 'QSSGDefaultMaterialPreparationResult::
    ~QSSGDefaultMaterialPreparationResult()': the destructor: Python removes
    its C++ QSSGDefaultMaterialPreparationResult by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGDefaultMaterialPreparationResult is created at the first use,
    not by 'QSSGDefaultMaterialPreparationResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGDefaultMaterialPreparationResult back gives a
    copy the ritual made for Python, in a new cute
    QSSGDefaultMaterialPreparationResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGDefaultMaterialPreparationResult'

  #  Qt's '~QSSGDefaultMaterialPreparationResult()'. Naming it makes this a
  #  value class: Python owns every C++ QSSGDefaultMaterialPreparationResult
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN36QSSGDefaultMaterialPreparationResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGDefaultMaterialPreparationResult, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  firstImage = Field()
  opacity = Field()
  renderableFlags = Field()
  dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstImage.GET
  def _getFirstImage(self) -> Optional[QSSGRenderableImage]:
    """
    Reads Qt's data member 'QSSGRenderableImage *
    QSSGDefaultMaterialPreparationResult::firstImage'.
    """
    #  reads the data member QSSGRenderableImage *
    #      QSSGDefaultMaterialPreparationResult::firstImage
    address = self.uglySide.call(
        'ritual_get_36QSSGDefaultMaterialPreparationResult10firstImage',
    )
    from . import QSSGRenderableImage
    return QSSGRenderableImage._cuteAt(address)

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGDefaultMaterialPreparationResult::opacity'.
    """
    #  reads the data member float
    #      QSSGDefaultMaterialPreparationResult::opacity
    return self.uglySide.call(
        'ritual_get_36QSSGDefaultMaterialPreparationResult7opacity',
    )

  @renderableFlags.GET
  def _getRenderableFlags(self) -> QSSGRenderableObjectFlags:
    """
    Reads Qt's data member 'QSSGRenderableObjectFlags
    QSSGDefaultMaterialPreparationResult::renderableFlags' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGDefaultMaterialPreparationResult. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGRenderableObjectFlags
    #      QSSGDefaultMaterialPreparationResult::renderableFlags
    address = self.uglySide.call(
        'ritual_get_36QSSGDefaultMaterialPreparationResult15renderableFlags',
    )
    from . import QSSGRenderableObjectFlags
    return QSSGRenderableObjectFlags._cuteInside(address, self)

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGDefaultMaterialPreparationResult::dirty'.
    """
    #  reads the data member bool QSSGDefaultMaterialPreparationResult::dirty
    return self.uglySide.call(
        'ritual_get_36QSSGDefaultMaterialPreparationResult5dirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @firstImage.SET
  def _setFirstImage(self, value: QSSGRenderableImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage *
    QSSGDefaultMaterialPreparationResult::firstImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableImage
    if not isinstance(value, (QSSGRenderableImage, NoneType)):
      raise TypeException('firstImage', value, QSSGRenderableImage, NoneType)
    #  writes the data member QSSGRenderableImage *
    #      QSSGDefaultMaterialPreparationResult::firstImage
    self.uglySide.call(
        'ritual_set_36QSSGDefaultMaterialPreparationResult10firstImage',
        self._addressOf(value),
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGDefaultMaterialPreparationResult::opacity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member float
    #      QSSGDefaultMaterialPreparationResult::opacity
    self.uglySide.call(
        'ritual_set_36QSSGDefaultMaterialPreparationResult7opacity', value,
    )

  @renderableFlags.SET
  def _setRenderableFlags(self, value: QSSGRenderableObjectFlags) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectFlags
    QSSGDefaultMaterialPreparationResult::renderableFlags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectFlags
    if not isinstance(value, QSSGRenderableObjectFlags):
      raise TypeException(
          'renderableFlags', value, QSSGRenderableObjectFlags)
    #  writes the data member QSSGRenderableObjectFlags
    #      QSSGDefaultMaterialPreparationResult::renderableFlags
    self.uglySide.call(
        'ritual_set_36QSSGDefaultMaterialPreparationResult15renderableFlags',
        self._valueOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGDefaultMaterialPreparationResult::dirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool
    #      QSSGDefaultMaterialPreparationResult::dirty
    self.uglySide.call(
        'ritual_set_36QSSGDefaultMaterialPreparationResult5dirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGDefaultMaterialPreparationResult:
    """
    Gives a new QSSGDefaultMaterialPreparationResult made by Qt's copy
    constructor: a C++ QSSGDefaultMaterialPreparationResult of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGDefaultMaterialPreparationResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGDefaultMaterialPreparationResult:
    """As '__copy__': C++ copies a QSSGDefaultMaterialPreparationResult whole."""
    return QSSGDefaultMaterialPreparationResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGDefaultMaterialPreparationResult) -> None:
    """
    Notes what was given, for Qt's 'QSSGDefaultMaterialPreparationResult::
    QSSGDefaultMaterialPreparationResult(const
    QSSGDefaultMaterialPreparationResult &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdefaultmaterialpreparationresult.html

    Parameters
    ----------

    other : QSSGDefaultMaterialPreparationResult
      Passed on as a value: Qt reads the C++
      QSSGDefaultMaterialPreparationResult, which stays Python's own.
    """
    #  QSSGDefaultMaterialPreparationResult::
    #      QSSGDefaultMaterialPreparationResult(const
    #      QSSGDefaultMaterialPreparationResult &other)
    self._noteCreation(
        QSSGDefaultMaterialPreparationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN36QSSGDefaultMaterialPreparationResultC1ERKS_',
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
