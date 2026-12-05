"""
QSSGMeshProcessingOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGMeshProcessingOptions to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGMeshProcessingOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMeshProcessingOptions: a plain Python object
  standing in front of one C++ QSSGMeshProcessingOptions.

  C++ hands a QSSGMeshProcessingOptions around as a copy, so every C++
  QSSGMeshProcessingOptions behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMeshProcessingOptions that has a ritual and that
  Python can call so far, 1 name in all: 'isCompatible'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGMeshProcessingOptions that Python can read are attributes, 2 in all:
  'lightmapPath', 'lightmapKey'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMeshProcessingOptions::~QSSGMeshProcessingOptions()': the
    destructor: Python removes its C++ QSSGMeshProcessingOptions by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGMeshProcessingOptions is created at the first use, not by
    'QSSGMeshProcessingOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMeshProcessingOptions back gives a copy the
    ritual made for Python, in a new cute QSSGMeshProcessingOptions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMeshProcessingOptions'

  #  Qt's '~QSSGMeshProcessingOptions()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGMeshProcessingOptions behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGMeshProcessingOptionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMeshProcessingOptions, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lightmapPath = Field()
  lightmapKey = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightmapPath.GET
  def _getLightmapPath(self) -> str:
    """
    Reads Qt's data member 'QString QSSGMeshProcessingOptions::lightmapPath'.
    """
    #  reads the data member QString QSSGMeshProcessingOptions::lightmapPath
    return self.uglySide.call(
        'ritual_get_25QSSGMeshProcessingOptions12lightmapPath',
    )

  @lightmapKey.GET
  def _getLightmapKey(self) -> str:
    """
    Reads Qt's data member 'QString QSSGMeshProcessingOptions::lightmapKey'.
    """
    #  reads the data member QString QSSGMeshProcessingOptions::lightmapKey
    return self.uglySide.call(
        'ritual_get_25QSSGMeshProcessingOptions11lightmapKey',
    )

  @overload(THIS)
  def isCompatible(self, other: QSSGMeshProcessingOptions) -> bool:
    """
    Calls Qt's 'bool QSSGMeshProcessingOptions::isCompatible(const
    QSSGMeshProcessingOptions &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshprocessingoptions.html#isCompatible

    Parameters
    ----------

    other : QSSGMeshProcessingOptions
      Passed on as a value: Qt reads the C++ QSSGMeshProcessingOptions, which
      stays Python's own.
    """
    #  bool QSSGMeshProcessingOptions::isCompatible(const
    #      QSSGMeshProcessingOptions &other) const
    return self.uglySide.call(
        'ritual_ZNK25QSSGMeshProcessingOptions12isCompatibleERKS_',
        self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightmapPath.SET
  def _setLightmapPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSSGMeshProcessingOptions::lightmapPath'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lightmapPath', value, str)
    #  writes the data member QString QSSGMeshProcessingOptions::lightmapPath
    self.uglySide.call(
        'ritual_set_25QSSGMeshProcessingOptions12lightmapPath', value,
    )

  @lightmapKey.SET
  def _setLightmapKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGMeshProcessingOptions::lightmapKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lightmapKey', value, str)
    #  writes the data member QString QSSGMeshProcessingOptions::lightmapKey
    self.uglySide.call(
        'ritual_set_25QSSGMeshProcessingOptions11lightmapKey', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMeshProcessingOptions:
    """
    Gives a new QSSGMeshProcessingOptions made by Qt's copy constructor: a
    C++ QSSGMeshProcessingOptions of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGMeshProcessingOptions(self)

  def __deepcopy__(self, memo: dict) -> QSSGMeshProcessingOptions:
    """As '__copy__': C++ copies a QSSGMeshProcessingOptions whole."""
    return QSSGMeshProcessingOptions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshProcessingOptions::QSSGMeshProcessingOptions()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshprocessingoptions.html
    """
    #  QSSGMeshProcessingOptions::QSSGMeshProcessingOptions()
    self._noteCreation(QSSGMeshProcessingOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGMeshProcessingOptionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMeshProcessingOptions) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshProcessingOptions::QSSGMeshProcessingOptions(const
    QSSGMeshProcessingOptions &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshprocessingoptions.html

    Parameters
    ----------

    other : QSSGMeshProcessingOptions
      Passed on as a value: Qt reads the C++ QSSGMeshProcessingOptions, which
      stays Python's own.
    """
    #  QSSGMeshProcessingOptions::QSSGMeshProcessingOptions(const
    #      QSSGMeshProcessingOptions &other)
    self._noteCreation(QSSGMeshProcessingOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGMeshProcessingOptionsC1ERKS_',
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
