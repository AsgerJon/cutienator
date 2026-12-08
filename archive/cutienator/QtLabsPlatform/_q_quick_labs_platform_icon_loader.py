"""
QQuickLabsPlatformIconLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformiconloader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformIconLoader to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickLabsPlatformIcon
  from ..QtCore import QObject
  from ..QtGui import QIcon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickLabsPlatformIcon = WAIT['QQuickLabsPlatformIcon']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLabsPlatformIconLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformIconLoader: a plain Python object
  standing in front of one C++ QQuickLabsPlatformIconLoader.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformIconLoader that has a ritual and
  that Python can call so far, 6 names in all: 'isEnabled', 'setEnabled',
  'toQIcon', 'icon', 'setIcon', 'loadIcon'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickLabsPlatformIconLoader
  that Python can read are attributes, 4 in all: 'm_parent', 'm_slot',
  'm_enabled', 'm_icon'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformIconLoader is created at the first use, not by
    'QQuickLabsPlatformIconLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLabsPlatformIconLoader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformIconLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformIconLoader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_parent = Field()
  m_slot = Field()
  m_enabled = Field()
  m_icon = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.GET
  def _getM_parent(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QQuickLabsPlatformIconLoader::m_parent'.
    """
    #  reads the data member QObject * QQuickLabsPlatformIconLoader::m_parent
    address = self.uglySide.call(
        'ritual_get_28QQuickLabsPlatformIconLoader8m_parent',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_slot.GET
  def _getM_slot(self) -> int:
    """
    Reads Qt's data member 'int QQuickLabsPlatformIconLoader::m_slot'.
    """
    #  reads the data member int QQuickLabsPlatformIconLoader::m_slot
    return self.uglySide.call(
        'ritual_get_28QQuickLabsPlatformIconLoader6m_slot',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformIconLoader::m_enabled'.
    """
    #  reads the data member bool QQuickLabsPlatformIconLoader::m_enabled
    return self.uglySide.call(
        'ritual_get_28QQuickLabsPlatformIconLoader9m_enabled',
    )

  @m_icon.GET
  def _getM_icon(self) -> QQuickLabsPlatformIcon:
    """
    Reads Qt's data member 'QQuickLabsPlatformIcon
    QQuickLabsPlatformIconLoader::m_icon' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickLabsPlatformIconLoader. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQuickLabsPlatformIcon
    #      QQuickLabsPlatformIconLoader::m_icon
    address = self.uglySide.call(
        'ritual_get_28QQuickLabsPlatformIconLoader6m_icon',
    )
    from . import QQuickLabsPlatformIcon
    return QQuickLabsPlatformIcon._cuteInside(address, self)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformIconLoader::isEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#isEnabled
    """
    #  bool QQuickLabsPlatformIconLoader::isEnabled() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickLabsPlatformIconLoader9isEnabledEv',
    )

  def toQIcon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QQuickLabsPlatformIconLoader::toQIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#toQIcon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QQuickLabsPlatformIconLoader::toQIcon() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickLabsPlatformIconLoader7toQIconEv',
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def icon(self) -> QQuickLabsPlatformIcon:
    """
    Calls Qt's 'QQuickLabsPlatformIcon QQuickLabsPlatformIconLoader::icon()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#icon

    Returns
    -------

    QQuickLabsPlatformIcon
      A new cute QQuickLabsPlatformIcon around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickLabsPlatformIcon QQuickLabsPlatformIconLoader::icon() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickLabsPlatformIconLoader4iconEv',
    )
    from . import QQuickLabsPlatformIcon
    return QQuickLabsPlatformIcon._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.SET
  def _setM_parent(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QQuickLabsPlatformIconLoader::m_parent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_parent', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QQuickLabsPlatformIconLoader::m_parent
    self.uglySide.call(
        'ritual_set_28QQuickLabsPlatformIconLoader8m_parent',
        self._addressOf(value, 'QObject'),
    )

  @m_slot.SET
  def _setM_slot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickLabsPlatformIconLoader::m_slot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_slot', value, int)
    #  writes the data member int QQuickLabsPlatformIconLoader::m_slot
    self.uglySide.call(
        'ritual_set_28QQuickLabsPlatformIconLoader6m_slot', value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformIconLoader::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickLabsPlatformIconLoader::m_enabled
    self.uglySide.call(
        'ritual_set_28QQuickLabsPlatformIconLoader9m_enabled', value,
    )

  @m_icon.SET
  def _setM_icon(self, value: QQuickLabsPlatformIcon) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformIcon
    QQuickLabsPlatformIconLoader::m_icon'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformIcon
    if not isinstance(value, QQuickLabsPlatformIcon):
      raise TypeException('m_icon', value, QQuickLabsPlatformIcon)
    #  writes the data member QQuickLabsPlatformIcon
    #      QQuickLabsPlatformIconLoader::m_icon
    self.uglySide.call(
        'ritual_set_28QQuickLabsPlatformIconLoader6m_icon',
        self._valueOf(value),
    )

  @overload(bool)
  def setEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIconLoader::setEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#setEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickLabsPlatformIconLoader::setEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN28QQuickLabsPlatformIconLoader10setEnabledEb', enabled,
    )

  @overload(QQuickLabsPlatformIcon)
  def setIcon(self, icon: QQuickLabsPlatformIcon) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIconLoader::setIcon(const
    QQuickLabsPlatformIcon &icon)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#setIcon

    Parameters
    ----------

    icon : QQuickLabsPlatformIcon
      Passed on as a value: Qt reads the C++ QQuickLabsPlatformIcon, which
      stays Python's own.
    """
    #  void QQuickLabsPlatformIconLoader::setIcon(const
    #      QQuickLabsPlatformIcon &icon)
    self.uglySide.call(
        'ritual_ZN28QQuickLabsPlatformIconLoader7setIconERK22QQuickLabsPlat'
        'formIcon',
        self._valueOf(icon),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QObject)
  @overload(int, NoneType)
  def __init__(self, slot: int, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickLabsPlatformIconLoader::QQuickLabsPlatformIconLoader(int slot,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html

    Parameters
    ----------

    slot : int
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickLabsPlatformIconLoader::QQuickLabsPlatformIconLoader(int slot,
    #      QObject *parent)
    self._noteCreation(
        QQuickLabsPlatformIconLoader, lambda: Rituals.callFrom(
            'QtLabsPlatform',
            'ritual_ZN28QQuickLabsPlatformIconLoaderC1EiP7QObject',
            slot, self._addressOf(parent, 'QObject'),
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

  def loadIcon(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIconLoader::loadIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformiconloader.html#loadIcon
    """
    #  void QQuickLabsPlatformIconLoader::loadIcon()
    self.uglySide.call('ritual_ZN28QQuickLabsPlatformIconLoader8loadIconEv')
