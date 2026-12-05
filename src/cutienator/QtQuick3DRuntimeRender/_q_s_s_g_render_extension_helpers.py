"""
QSSGRenderExtensionHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGExtensionId

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiTexture
  from . import QSSGFrameData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTexture = WAIT['QRhiTexture']
  QSSGFrameData = WAIT['QSSGFrameData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderExtensionHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderExtensionHelpers: a plain Python object
  standing in front of one C++ QSSGRenderExtensionHelpers.

  C++ hands a QSSGRenderExtensionHelpers around as a copy, so every C++
  QSSGRenderExtensionHelpers behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderExtensionHelpers that has a ritual and
  that Python can call so far, 1 name in all: 'registerRenderResult'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderExtensionHelpers::~QSSGRenderExtensionHelpers()': the
    destructor: Python removes its C++ QSSGRenderExtensionHelpers by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QSSGRenderExtensionHelpers is created at the first use, not by
    'QSSGRenderExtensionHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderExtensionHelpers back gives a copy the
    ritual made for Python, in a new cute QSSGRenderExtensionHelpers.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGFrameData, QSSGExtensionId, QRhiTexture)
  @overload(QSSGFrameData, QSSGExtensionId, NoneType)
  def registerRenderResult(
      frameData: QSSGFrameData,
      extension: QSSGExtensionId,
      texture: Optional[QRhiTexture],
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderExtensionHelpers::registerRenderResult(const
    QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
    *texture)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextensionhelpers.html

    Parameters
    ----------

    frameData : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.

    extension : QSSGExtensionId
      Passed on as its number.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRenderExtensionHelpers::registerRenderResult(const
    #      QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
    #      *texture)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderExtensionHelpers20registerRenderResultERK13QS'
        'SGFrameData15QSSGExtensionIdP11QRhiTexture',
        CuteMixin._valueOf(frameData), extension.value,
        CuteMixin._addressOf(texture),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderExtensionHelpers'

  #  Qt's '~QSSGRenderExtensionHelpers()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderExtensionHelpers behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGRenderExtensionHelpersD1Ev'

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

  def __copy__(self) -> QSSGRenderExtensionHelpers:
    """
    Gives a new QSSGRenderExtensionHelpers made by Qt's copy constructor: a
    C++ QSSGRenderExtensionHelpers of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRenderExtensionHelpers(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderExtensionHelpers:
    """As '__copy__': C++ copies a QSSGRenderExtensionHelpers whole."""
    return QSSGRenderExtensionHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGRenderExtensionHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderExtensionHelpers::QSSGRenderExtensionHelpers(const
    QSSGRenderExtensionHelpers &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextensionhelpers.html

    Parameters
    ----------

    other : QSSGRenderExtensionHelpers
      Passed on as a value: Qt reads the C++ QSSGRenderExtensionHelpers,
      which stays Python's own.
    """
    #  QSSGRenderExtensionHelpers::QSSGRenderExtensionHelpers(const
    #      QSSGRenderExtensionHelpers &other)
    self._noteCreation(QSSGRenderExtensionHelpers, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGRenderExtensionHelpersC1ERKS_',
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
