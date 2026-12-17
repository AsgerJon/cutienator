"""
QVulkanLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost, save
#  '_setName' and '_setDescription', written by hand on 2026-12-15, and
#  '__eq__', written by hand on 2026-12-17, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any



class QVulkanLayer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVulkanLayer: a plain Python object standing in front
  of one C++ QVulkanLayer.

  C++ hands a QVulkanLayer around as a copy, so every C++ QVulkanLayer behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QVulkanLayer yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QVulkanLayer that Python can
  read are attributes, 4 in all: 'name', 'version', 'specVersion',
  'description'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVulkanLayer::~QVulkanLayer()': the destructor: Python removes its
    C++ QVulkanLayer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QVulkanLayer is created by 'QVulkanLayer(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVulkanLayer back gives a copy the ritual made for
    Python, in a new cute QVulkanLayer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanLayer'

  #  Qt's '~QVulkanLayer()'. Naming it makes this a value class: Python owns
  #  every C++ QVulkanLayer behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QVulkanLayerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVulkanLayer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  version = Field()
  specVersion = Field()
  description = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QVulkanLayer::name' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVulkanLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QVulkanLayer::name
    address = self.uglySide.call('ritual_get_12QVulkanLayer4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'uint32_t QVulkanLayer::version'.
    """
    #  reads the data member uint32_t QVulkanLayer::version
    return self.uglySide.call('ritual_get_12QVulkanLayer7version')

  @specVersion.GET
  def _getSpecVersion(self) -> QVersionNumber:
    """
    Reads Qt's data member 'QVersionNumber QVulkanLayer::specVersion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVulkanLayer. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVersionNumber QVulkanLayer::specVersion
    address = self.uglySide.call('ritual_get_12QVulkanLayer11specVersion')
    from ..QtCore import QVersionNumber
    return QVersionNumber._cuteInside(address, self)

  @description.GET
  def _getDescription(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QVulkanLayer::description' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QVulkanLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QVulkanLayer::description
    address = self.uglySide.call('ritual_get_12QVulkanLayer11description')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QVulkanLayer::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    from ..cute import BytesLike
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QVulkanLayer::name
    self.uglySide.call(
        'ritual_set_12QVulkanLayer4name', self._valueOf(value),
    )

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QVulkanLayer::version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member uint32_t QVulkanLayer::version
    self.uglySide.call('ritual_set_12QVulkanLayer7version', value)

  @specVersion.SET
  def _setSpecVersion(self, value: QVersionNumber) -> None:
    """
    Writes Qt's data member 'QVersionNumber QVulkanLayer::specVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVersionNumber
    if not isinstance(value, QVersionNumber):
      raise TypeException('specVersion', value, QVersionNumber)
    #  writes the data member QVersionNumber QVulkanLayer::specVersion
    self.uglySide.call(
        'ritual_set_12QVulkanLayer11specVersion', self._valueOf(value),
    )

  @description.SET
  def _setDescription(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QVulkanLayer::description'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    from ..cute import BytesLike
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('description', value, QByteArray)
    #  writes the data member QByteArray QVulkanLayer::description
    self.uglySide.call(
        'ritual_set_12QVulkanLayer11description', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVulkanLayer:
    """
    Gives a new QVulkanLayer made by Qt's copy constructor: a C++
    QVulkanLayer of its own, which Python owns, holding what this one holds.
    """
    return QVulkanLayer(self)

  def __deepcopy__(self, memo: dict) -> QVulkanLayer:
    """As '__copy__': C++ copies a QVulkanLayer whole."""
    return QVulkanLayer(self)

  def __eq__(self, other: object) -> Any:
    """
    Says whether two objects have the same 'name', 'version' and
    'specVersion': Qt's 'bool operator==(const QVulkanLayer &lhs, const
    QVulkanLayer &rhs)'. NotImplemented for another class. Written by hand on
    2026-12-17.
    """
    if not isinstance(other, QVulkanLayer):
      return NotImplemented
    # bool operator==(const QVulkanLayer &lhs, const QVulkanLayer &rhs)
    return (self.name == other.name and self.version == other.version
            and self.specVersion == other.specVersion)

  __hash__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVulkanLayer::QVulkanLayer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanlayer.html#QVulkanLayer
    """
    #  QVulkanLayer::QVulkanLayer()
    self._noteCreation(QVulkanLayer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QVulkanLayerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVulkanLayer) -> None:
    """
    Calls Qt's 'QVulkanLayer::QVulkanLayer(const QVulkanLayer &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanlayer.html#QVulkanLayer

    Parameters
    ----------

    other : QVulkanLayer
      Passed on as a value: Qt reads the C++ QVulkanLayer, which stays
      Python's own.
    """
    #  QVulkanLayer::QVulkanLayer(const QVulkanLayer &other)
    self._noteCreation(QVulkanLayer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QVulkanLayerC1ERKS_', self._valueOf(other),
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
