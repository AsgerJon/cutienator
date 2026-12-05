"""
QSSGShaderLight binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderLight to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class QSSGShaderLight(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderLight: a plain Python object standing in
  front of one C++ QSSGShaderLight.

  C++ hands a QSSGShaderLight around as a copy, so every C++ QSSGShaderLight
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGShaderLight that has a ritual and that Python
  can call so far, 1 name in all: '__lt__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGShaderLight that Python
  can read are attributes, 3 in all: 'light', 'shadows', 'direction'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderLight::~QSSGShaderLight()': the destructor: Python
    removes its C++ QSSGShaderLight by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderLight is created at the first use, not by
    'QSSGShaderLight(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderLight back gives a copy the ritual made for
    Python, in a new cute QSSGShaderLight.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderLight'

  #  Qt's '~QSSGShaderLight()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGShaderLight behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSSGShaderLightD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderLight, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  light = Field()
  shadows = Field()
  direction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @light.GET
  def _getLight(self) -> Optional[QSSGRenderLight]:
    """
    Reads Qt's data member 'QSSGRenderLight * QSSGShaderLight::light'.
    """
    #  reads the data member QSSGRenderLight * QSSGShaderLight::light
    address = self.uglySide.call('ritual_get_15QSSGShaderLight5light')
    from . import QSSGRenderLight
    return QSSGRenderLight._cuteAt(address)

  @shadows.GET
  def _getShadows(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGShaderLight::shadows'.
    """
    #  reads the data member bool QSSGShaderLight::shadows
    return self.uglySide.call('ritual_get_15QSSGShaderLight7shadows')

  @direction.GET
  def _getDirection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGShaderLight::direction' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGShaderLight. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGShaderLight::direction
    address = self.uglySide.call('ritual_get_15QSSGShaderLight9direction')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @light.SET
  def _setLight(self, value: QSSGRenderLight) -> None:
    """
    Writes Qt's data member 'QSSGRenderLight * QSSGShaderLight::light'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderLight
    if not isinstance(value, (QSSGRenderLight, NoneType)):
      raise TypeException('light', value, QSSGRenderLight, NoneType)
    #  writes the data member QSSGRenderLight * QSSGShaderLight::light
    self.uglySide.call(
        'ritual_set_15QSSGShaderLight5light', self._addressOf(value),
    )

  @shadows.SET
  def _setShadows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGShaderLight::shadows'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shadows', value, bool)
    #  writes the data member bool QSSGShaderLight::shadows
    self.uglySide.call('ritual_set_15QSSGShaderLight7shadows', value)

  @direction.SET
  def _setDirection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGShaderLight::direction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('direction', value, QVector3D)
    #  writes the data member QVector3D QSSGShaderLight::direction
    self.uglySide.call(
        'ritual_set_15QSSGShaderLight9direction', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderLight:
    """
    Gives a new QSSGShaderLight made by Qt's copy constructor: a C++
    QSSGShaderLight of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGShaderLight(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderLight:
    """As '__copy__': C++ copies a QSSGShaderLight whole."""
    return QSSGShaderLight(self)

  @overload(THIS)
  def __lt__(self, o: QSSGShaderLight) -> bool:
    """
    Calls Qt's 'bool QSSGShaderLight::operator<(const QSSGShaderLight &o)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgshaderlight.html#operator<

    Parameters
    ----------

    o : QSSGShaderLight
      Passed on as a value: Qt reads the C++ QSSGShaderLight, which stays
      Python's own.
    """
    #  bool QSSGShaderLight::operator<(const QSSGShaderLight &o) const
    return self.uglySide.call(
        'ritual_ZNK15QSSGShaderLightltERKS_', self._valueOf(o),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderLight::QSSGShaderLight()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlight.html#QSSGShaderLight
    """
    #  QSSGShaderLight::QSSGShaderLight()
    self._noteCreation(QSSGShaderLight, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGShaderLightC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderLight) -> None:
    """
    Notes what was given, for Qt's 'QSSGShaderLight::QSSGShaderLight(const
    QSSGShaderLight &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderlight.html#QSSGShaderLight

    Parameters
    ----------

    other : QSSGShaderLight
      Passed on as a value: Qt reads the C++ QSSGShaderLight, which stays
      Python's own.
    """
    #  QSSGShaderLight::QSSGShaderLight(const QSSGShaderLight &other)
    self._noteCreation(QSSGShaderLight, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN15QSSGShaderLightC1ERKS_',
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
