"""
QVulkanExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qvulkaninstance.h, Qt 6.12.0. Changes made here are lost, save
#  '_setName', written by hand on 2026-12-15, and '__eq__', written by hand
#  on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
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



class QVulkanExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVulkanExtension: a plain Python object standing in
  front of one C++ QVulkanExtension.

  C++ hands a QVulkanExtension around as a copy, so every C++
  QVulkanExtension behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QVulkanExtension yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QVulkanExtension that Python
  can read are attributes, 2 in all: 'name', 'version'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVulkanExtension::~QVulkanExtension()': the destructor: Python
    removes its C++ QVulkanExtension by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QVulkanExtension is created by 'QVulkanExtension(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVulkanExtension back gives a copy the ritual made
    for Python, in a new cute QVulkanExtension.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanExtension'

  #  Qt's '~QVulkanExtension()'. Naming it makes this a value class: Python
  #  owns every C++ QVulkanExtension behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QVulkanExtensionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVulkanExtension, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QVulkanExtension::name' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QVulkanExtension. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QVulkanExtension::name
    address = self.uglySide.call('ritual_get_16QVulkanExtension4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'uint32_t QVulkanExtension::version'.
    """
    #  reads the data member uint32_t QVulkanExtension::version
    return self.uglySide.call('ritual_get_16QVulkanExtension7version')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QVulkanExtension::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    from ..cute import BytesLike
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QVulkanExtension::name
    self.uglySide.call(
        'ritual_set_16QVulkanExtension4name', self._valueOf(value),
    )

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QVulkanExtension::version'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member uint32_t QVulkanExtension::version
    self.uglySide.call('ritual_set_16QVulkanExtension7version', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVulkanExtension:
    """
    Gives a new QVulkanExtension made by Qt's copy constructor: a C++
    QVulkanExtension of its own, which Python owns, holding what this one
    holds.
    """
    return QVulkanExtension(self)

  def __deepcopy__(self, memo: dict) -> QVulkanExtension:
    """As '__copy__': C++ copies a QVulkanExtension whole."""
    return QVulkanExtension(self)

  def __eq__(self, other: object) -> Any:
    """
    Says whether two objects have the same 'name' and 'version': Qt's 'bool
    operator==(const QVulkanExtension &lhs, const QVulkanExtension &rhs)'.
    NotImplemented for another class. Written by hand on 2026-12-17.
    """
    if not isinstance(other, QVulkanExtension):
      return NotImplemented
    # bool operator==(const QVulkanExtension &lhs, const QVulkanExtension
    #      &rhs)
    return self.name == other.name and self.version == other.version

  __hash__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVulkanExtension::QVulkanExtension()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanextension.html#QVulkanExtension
    """
    #  QVulkanExtension::QVulkanExtension()
    self._noteCreation(QVulkanExtension, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QVulkanExtensionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVulkanExtension) -> None:
    """
    Calls Qt's 'QVulkanExtension::QVulkanExtension(const QVulkanExtension
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qvulkanextension.html#QVulkanExtension

    Parameters
    ----------

    other : QVulkanExtension
      Passed on as a value: Qt reads the C++ QVulkanExtension, which stays
      Python's own.
    """
    #  QVulkanExtension::QVulkanExtension(const QVulkanExtension &other)
    self._noteCreation(QVulkanExtension, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QVulkanExtensionC1ERKS_', self._valueOf(other),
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
