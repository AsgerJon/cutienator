"""
QSSGSkyIblPrefilterTargets binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSkyIblPrefilterTargets to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QSSGSkyIblPrefilterTargets(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSkyIblPrefilterTargets: a plain Python object
  standing in front of one C++ QSSGSkyIblPrefilterTargets.

  C++ hands a QSSGSkyIblPrefilterTargets around as a copy, so every C++
  QSSGSkyIblPrefilterTargets behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGSkyIblPrefilterTargets yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSkyIblPrefilterTargets that Python can read are attributes, 2 in all:
  'mipmapCount', 'renderPassDesc'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSkyIblPrefilterTargets::~QSSGSkyIblPrefilterTargets()': the
    destructor: Python removes its C++ QSSGSkyIblPrefilterTargets by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSkyIblPrefilterTargets is created at the first use, not by
    'QSSGSkyIblPrefilterTargets(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSkyIblPrefilterTargets back gives a copy the
    ritual made for Python, in a new cute QSSGSkyIblPrefilterTargets.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSkyIblPrefilterTargets'

  #  Qt's '~QSSGSkyIblPrefilterTargets()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGSkyIblPrefilterTargets behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QSSGSkyIblPrefilterTargetsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSkyIblPrefilterTargets, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  mipmapCount = Field()
  renderPassDesc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mipmapCount.GET
  def _getMipmapCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGSkyIblPrefilterTargets::mipmapCount'.
    """
    #  reads the data member int QSSGSkyIblPrefilterTargets::mipmapCount
    return self.uglySide.call(
        'ritual_get_26QSSGSkyIblPrefilterTargets11mipmapCount',
    )

  @renderPassDesc.GET
  def _getRenderPassDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGSkyIblPrefilterTargets::renderPassDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGSkyIblPrefilterTargets::renderPassDesc
    address = self.uglySide.call(
        'ritual_get_26QSSGSkyIblPrefilterTargets14renderPassDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mipmapCount.SET
  def _setMipmapCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGSkyIblPrefilterTargets::mipmapCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipmapCount', value, int)
    #  writes the data member int QSSGSkyIblPrefilterTargets::mipmapCount
    self.uglySide.call(
        'ritual_set_26QSSGSkyIblPrefilterTargets11mipmapCount', value,
    )

  @renderPassDesc.SET
  def _setRenderPassDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGSkyIblPrefilterTargets::renderPassDesc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'renderPassDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGSkyIblPrefilterTargets::renderPassDesc
    self.uglySide.call(
        'ritual_set_26QSSGSkyIblPrefilterTargets14renderPassDesc',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGSkyIblPrefilterTargets:
    """
    Gives a new QSSGSkyIblPrefilterTargets made by Qt's copy constructor: a
    C++ QSSGSkyIblPrefilterTargets of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGSkyIblPrefilterTargets(self)

  def __deepcopy__(self, memo: dict) -> QSSGSkyIblPrefilterTargets:
    """As '__copy__': C++ copies a QSSGSkyIblPrefilterTargets whole."""
    return QSSGSkyIblPrefilterTargets(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgskyiblprefiltertargets.html
    """
    #  QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets()
    self._noteCreation(QSSGSkyIblPrefilterTargets, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGSkyIblPrefilterTargetsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGSkyIblPrefilterTargets) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets(const
    QSSGSkyIblPrefilterTargets &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgskyiblprefiltertargets.html

    Parameters
    ----------

    other : QSSGSkyIblPrefilterTargets
      Passed on as a value: Qt reads the C++ QSSGSkyIblPrefilterTargets,
      which stays Python's own.
    """
    #  QSSGSkyIblPrefilterTargets::QSSGSkyIblPrefilterTargets(const
    #      QSSGSkyIblPrefilterTargets &other)
    self._noteCreation(QSSGSkyIblPrefilterTargets, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN26QSSGSkyIblPrefilterTargetsC1ERKS_',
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
