"""
QSSGRenderSkin binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskin_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSkin to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSSGRenderTextureData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray


class QSSGRenderSkin(QSSGRenderTextureData):
  """
  The cute side of Qt's QSSGRenderSkin: a plain Python object standing in
  front of one C++ QSSGRenderSkin.

  It is built on the cute 'QSSGRenderTextureData', as Qt's QSSGRenderSkin is
  built on Qt's QSSGRenderTextureData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderSkin that has a ritual and that Python can
  call so far, 1 name in all: 'boneData'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSSGRenderSkin that Python
  can read are attributes, 1 in all: 'boneCount'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSkin::~QSSGRenderSkin()': the destructor: Python never
    removes a C++ QSSGRenderSkin.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderSkin is created at the first use, not by
    'QSSGRenderSkin(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderSkin.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSkin'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSkin, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  boneCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @boneCount.GET
  def _getBoneCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderSkin::boneCount'.
    """
    #  reads the data member quint32 QSSGRenderSkin::boneCount
    return self.uglySide.call('ritual_get_14QSSGRenderSkin9boneCount')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @boneCount.SET
  def _setBoneCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderSkin::boneCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boneCount', value, int)
    #  writes the data member quint32 QSSGRenderSkin::boneCount
    self.uglySide.call('ritual_set_14QSSGRenderSkin9boneCount', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderSkin::QSSGRenderSkin()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderskin.html#QSSGRenderSkin
    """
    #  QSSGRenderSkin::QSSGRenderSkin()
    self._noteCreation(QSSGRenderSkin, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN14QSSGRenderSkinC1Ev',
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

  def boneData(self) -> Optional[QByteArray]:
    """
    Calls Qt's 'QByteArray &QSSGRenderSkin::boneData()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderskin.html#boneData

    Returns
    -------

    Optional[QByteArray]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QByteArray &QSSGRenderSkin::boneData()
    address = self.uglySide.call('ritual_ZN14QSSGRenderSkin8boneDataEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)
