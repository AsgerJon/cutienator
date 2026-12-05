"""
QVulkanAdapter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVulkanAdapter to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QRhiAdapter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiDriverInfo


class QVulkanAdapter(QRhiAdapter):
  """
  The cute side of Qt's QVulkanAdapter: a plain Python object standing in
  front of one C++ QVulkanAdapter.

  It is built on the cute 'QRhiAdapter', as Qt's QVulkanAdapter is built on
  Qt's QRhiAdapter, and has everything that class has.

  C++ hands a QVulkanAdapter around as a copy, so every C++ QVulkanAdapter
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVulkanAdapter that has a ritual and that Python can
  call so far, 1 name in all: 'info'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QVulkanAdapter that Python can
  read are attributes, 2 in all: 'physDev', 'adapterInfo'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVulkanAdapter::~QVulkanAdapter()': the destructor: Python removes
    its C++ QVulkanAdapter by it, and has no other use for it.
  - Qt's 'writes the data member VkPhysicalDevice QVulkanAdapter::physDev': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVulkanAdapter is created at the first use, not by
    'QVulkanAdapter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVulkanAdapter back gives a copy the ritual made for
    Python, in a new cute QVulkanAdapter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanAdapter'

  #  A C++ QVulkanAdapter Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVulkanAdapter'

  #  Qt's '~QVulkanAdapter()'. Naming it makes this a value class: Python
  #  owns every C++ QVulkanAdapter behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QVulkanAdapterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVulkanAdapter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  physDev = Field()
  adapterInfo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @physDev.GET
  def _getPhysDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPhysicalDevice QVulkanAdapter::physDev'.
    """
    #  reads the data member VkPhysicalDevice QVulkanAdapter::physDev
    return self.uglySide.call('ritual_get_14QVulkanAdapter7physDev')

  @adapterInfo.GET
  def _getAdapterInfo(self) -> QRhiDriverInfo:
    """
    Reads Qt's data member 'QRhiDriverInfo QVulkanAdapter::adapterInfo' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVulkanAdapter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRhiDriverInfo QVulkanAdapter::adapterInfo
    address = self.uglySide.call('ritual_get_14QVulkanAdapter11adapterInfo')
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteInside(address, self)

  def info(self) -> QRhiDriverInfo:
    """
    Calls Qt's 'QRhiDriverInfo QVulkanAdapter::info() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanadapter.html#info

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns it.
    """
    #  QRhiDriverInfo QVulkanAdapter::info() const
    ritual = 'ritual_ZNK14QVulkanAdapter4infoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QVulkanAdapter4infoEv'
    address = self.uglySide.call(ritual)
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @adapterInfo.SET
  def _setAdapterInfo(self, value: QRhiDriverInfo) -> None:
    """
    Writes Qt's data member 'QRhiDriverInfo QVulkanAdapter::adapterInfo'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiDriverInfo
    if not isinstance(value, QRhiDriverInfo):
      raise TypeException('adapterInfo', value, QRhiDriverInfo)
    #  writes the data member QRhiDriverInfo QVulkanAdapter::adapterInfo
    self.uglySide.call(
        'ritual_set_14QVulkanAdapter11adapterInfo', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVulkanAdapter:
    """
    Gives a new QVulkanAdapter made by Qt's copy constructor: a C++
    QVulkanAdapter of its own, which Python owns, holding what this one
    holds.
    """
    return QVulkanAdapter(self)

  def __deepcopy__(self, memo: dict) -> QVulkanAdapter:
    """As '__copy__': C++ copies a QVulkanAdapter whole."""
    return QVulkanAdapter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVulkanAdapter::QVulkanAdapter()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanadapter.html#QVulkanAdapter
    """
    #  QVulkanAdapter::QVulkanAdapter()
    self._noteCreation(QVulkanAdapter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QVulkanAdapterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVulkanAdapter) -> None:
    """
    Notes what was given, for Qt's 'QVulkanAdapter::QVulkanAdapter(const
    QVulkanAdapter &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvulkanadapter.html#QVulkanAdapter

    Parameters
    ----------

    other : QVulkanAdapter
      Passed on as a value: Qt reads the C++ QVulkanAdapter, which stays
      Python's own.
    """
    #  QVulkanAdapter::QVulkanAdapter(const QVulkanAdapter &other)
    self._noteCreation(QVulkanAdapter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QVulkanAdapterC1ERKS_', self._valueOf(other),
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
