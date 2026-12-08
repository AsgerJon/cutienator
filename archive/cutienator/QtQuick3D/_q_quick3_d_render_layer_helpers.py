"""
QQuick3DRenderLayerHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DRenderLayerHelpers to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
  from ..QtQuick3DRuntimeRender import QSSGRenderLayer
  from . import QQuick3DViewport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DViewport = WAIT['QQuick3DViewport']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DRenderLayerHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DRenderLayerHelpers: a plain Python object
  standing in front of one C++ QQuick3DRenderLayerHelpers.

  C++ hands a QQuick3DRenderLayerHelpers around as a copy, so every C++
  QQuick3DRenderLayerHelpers behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuick3DRenderLayerHelpers that has a ritual and
  that Python can call so far, 1 name in all: 'updateLayerNodeHelper'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DRenderLayerHelpers::~QQuick3DRenderLayerHelpers()': the
    destructor: Python removes its C++ QQuick3DRenderLayerHelpers by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DRenderLayerHelpers is created at the first use, not by
    'QQuick3DRenderLayerHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DRenderLayerHelpers back gives a copy the
    ritual made for Python, in a new cute QQuick3DRenderLayerHelpers.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QQuick3DViewport, QSSGRenderContextInterface, QSSGRenderLayer, bool,
      bool,
  )
  @overload(QQuick3DViewport, NoneType, QSSGRenderLayer, bool, bool)
  def updateLayerNodeHelper(
      view3D: QQuick3DViewport,
      rci: Optional[QSSGRenderContextInterface],
      layerNode: QSSGRenderLayer,
      aaIsDirty: bool,
      temporalIsDirty: bool,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'void QQuick3DRenderLayerHelpers::updateLayerNodeHelper(const
    QQuick3DViewport &view3D, const
    std::shared_ptr<QSSGRenderContextInterface> &rci, QSSGRenderLayer
    &layerNode, bool &aaIsDirty, bool &temporalIsDirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderlayerhelpers.html

    Parameters
    ----------

    view3D : QQuick3DViewport
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rci : Optional[QSSGRenderContextInterface]
      Passed on as a std::shared_ptr<QSSGRenderContextInterface> Qt shares
      the object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    layerNode : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    aaIsDirty : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    temporalIsDirty : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, bool]
      What Qt left in 'aaIsDirty' and 'temporalIsDirty', in that order.
    """
    #  void QQuick3DRenderLayerHelpers::updateLayerNodeHelper(const
    #      QQuick3DViewport &view3D, const
    #      std::shared_ptr<QSSGRenderContextInterface> &rci, QSSGRenderLayer
    #      &layerNode, bool &aaIsDirty, bool &temporalIsDirty)
    aaIsDirty = ctypes.c_bool(aaIsDirty)
    temporalIsDirty = ctypes.c_bool(temporalIsDirty)
    Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN26QQuick3DRenderLayerHelpers21updateLayerNodeHelperERK16Q'
        'Quick3DViewportRKSt10shared_ptrI26QSSGRenderContextInterfaceER15QS'
        'SGRenderLayerRbSA_',
        CuteMixin._addressOf(view3D), CuteMixin._sharedOf(rci, 'QtQuick3D',
        'QQuick3DRenderLayerHelpers__ssp_QSSGRenderContextInterface'),
        CuteMixin._addressOf(layerNode), ctypes.addressof(aaIsDirty),
        ctypes.addressof(temporalIsDirty),
    )
    return aaIsDirty.value, temporalIsDirty.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DRenderLayerHelpers'

  #  Qt's '~QQuick3DRenderLayerHelpers()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DRenderLayerHelpers behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuick3DRenderLayerHelpersD1Ev'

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

  def __copy__(self) -> QQuick3DRenderLayerHelpers:
    """
    Gives a new QQuick3DRenderLayerHelpers made by Qt's copy constructor: a
    C++ QQuick3DRenderLayerHelpers of its own, which Python owns, holding
    what this one holds.
    """
    return QQuick3DRenderLayerHelpers(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DRenderLayerHelpers:
    """As '__copy__': C++ copies a QQuick3DRenderLayerHelpers whole."""
    return QQuick3DRenderLayerHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderlayerhelpers.html
    """
    #  QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers()
    self._noteCreation(QQuick3DRenderLayerHelpers, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN26QQuick3DRenderLayerHelpersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DRenderLayerHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers(const
    QQuick3DRenderLayerHelpers &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3drenderlayerhelpers.html

    Parameters
    ----------

    other : QQuick3DRenderLayerHelpers
      Passed on as a value: Qt reads the C++ QQuick3DRenderLayerHelpers,
      which stays Python's own.
    """
    #  QQuick3DRenderLayerHelpers::QQuick3DRenderLayerHelpers(const
    #      QQuick3DRenderLayerHelpers &other)
    self._noteCreation(QQuick3DRenderLayerHelpers, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN26QQuick3DRenderLayerHelpersC1ERKS_',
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
