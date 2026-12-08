"""
QQuickLabsPlatformIcon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformicon_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformIcon to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class QQuickLabsPlatformIcon(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformIcon: a plain Python object
  standing in front of one C++ QQuickLabsPlatformIcon.

  C++ hands a QQuickLabsPlatformIcon around as a copy, so every C++
  QQuickLabsPlatformIcon behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformIcon that has a ritual and that
  Python can call so far, 8 names in all: 'source', 'setSource', 'name',
  'setName', 'isMask', 'setMask', '__eq__', '__ne__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickLabsPlatformIcon that Python can read are attributes, 3 in all:
  'm_mask', 'm_source', 'm_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickLabsPlatformIcon::qt_qmlMarker_anonymous()': one of Qt's
    own inner workings.
  - Qt's 'QQuickLabsPlatformIcon::~QQuickLabsPlatformIcon()': the destructor:
    Python removes its C++ QQuickLabsPlatformIcon by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformIcon is created at the first use, not by
    'QQuickLabsPlatformIcon(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickLabsPlatformIcon back gives a copy the ritual
    made for Python, in a new cute QQuickLabsPlatformIcon.
  """

  #  The enums Qt writes inside QQuickLabsPlatformIcon, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickLabsPlatformIcon::QmlIsAnonymous' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformIcon'

  #  Qt's '~QQuickLabsPlatformIcon()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickLabsPlatformIcon behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QQuickLabsPlatformIconD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformIcon, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mask = Field()
  m_source = Field()
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mask.GET
  def _getM_mask(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformIcon::m_mask'.
    """
    #  reads the data member bool QQuickLabsPlatformIcon::m_mask
    return self.uglySide.call('ritual_get_22QQuickLabsPlatformIcon6m_mask')

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickLabsPlatformIcon::m_source' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickLabsPlatformIcon. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuickLabsPlatformIcon::m_source
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformIcon8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QQuickLabsPlatformIcon::m_name'.
    """
    #  reads the data member QString QQuickLabsPlatformIcon::m_name
    return self.uglySide.call('ritual_get_22QQuickLabsPlatformIcon6m_name')

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickLabsPlatformIcon::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformicon.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickLabsPlatformIcon::source() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformIcon6sourceEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QQuickLabsPlatformIcon::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformicon.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickLabsPlatformIcon::name() const
    return self.uglySide.call('ritual_ZNK22QQuickLabsPlatformIcon4nameEv')

  def isMask(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformIcon::isMask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformicon.html#isMask
    """
    #  bool QQuickLabsPlatformIcon::isMask() const
    return self.uglySide.call('ritual_ZNK22QQuickLabsPlatformIcon6isMaskEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mask.SET
  def _setM_mask(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformIcon::m_mask'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mask', value, bool)
    #  writes the data member bool QQuickLabsPlatformIcon::m_mask
    self.uglySide.call('ritual_set_22QQuickLabsPlatformIcon6m_mask', value)

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickLabsPlatformIcon::m_source'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuickLabsPlatformIcon::m_source
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformIcon8m_source', self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickLabsPlatformIcon::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QQuickLabsPlatformIcon::m_name
    self.uglySide.call('ritual_set_22QQuickLabsPlatformIcon6m_name', value)

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIcon::setSource(const QUrl &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#setSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickLabsPlatformIcon::setSource(const QUrl &source)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformIcon9setSourceERK4QUrl',
        self._valueOf(source),
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIcon::setName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickLabsPlatformIcon::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformIcon7setNameERK7QString', name,
    )

  @overload(bool)
  def setMask(self, mask: bool) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformIcon::setMask(bool mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#setMask

    Parameters
    ----------

    mask : bool
      Passed on as it is.
    """
    #  void QQuickLabsPlatformIcon::setMask(bool mask)
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformIcon7setMaskEb', mask)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickLabsPlatformIcon:
    """
    Gives a new QQuickLabsPlatformIcon made by Qt's copy constructor: a C++
    QQuickLabsPlatformIcon of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickLabsPlatformIcon(self)

  def __deepcopy__(self, memo: dict) -> QQuickLabsPlatformIcon:
    """As '__copy__': C++ copies a QQuickLabsPlatformIcon whole."""
    return QQuickLabsPlatformIcon(self)

  @overload(THIS)
  def __eq__(self, other: QQuickLabsPlatformIcon) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformIcon::operator==(const
    QQuickLabsPlatformIcon &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#operator==

    Parameters
    ----------

    other : QQuickLabsPlatformIcon
      Passed on as a value: Qt reads the C++ QQuickLabsPlatformIcon, which
      stays Python's own.
    """
    #  bool QQuickLabsPlatformIcon::operator==(const QQuickLabsPlatformIcon
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformIconeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QQuickLabsPlatformIcon) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformIcon::operator!=(const
    QQuickLabsPlatformIcon &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#operator!=

    Parameters
    ----------

    other : QQuickLabsPlatformIcon
      Passed on as a value: Qt reads the C++ QQuickLabsPlatformIcon, which
      stays Python's own.
    """
    #  bool QQuickLabsPlatformIcon::operator!=(const QQuickLabsPlatformIcon
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformIconneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'QQuickLabsPlatformIcon::QQuickLabsPlatformIcon()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#QQuickLabsPlatformIcon
    """
    #  QQuickLabsPlatformIcon::QQuickLabsPlatformIcon()
    self._noteCreation(QQuickLabsPlatformIcon, lambda: Rituals.callFrom(
        'QtLabsPlatform', 'ritual_ZN22QQuickLabsPlatformIconC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickLabsPlatformIcon) -> None:
    """
    Notes what was given, for Qt's
    'QQuickLabsPlatformIcon::QQuickLabsPlatformIcon(const
    QQuickLabsPlatformIcon &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformicon.html#QQuickLabsPlatformIcon

    Parameters
    ----------

    other : QQuickLabsPlatformIcon
      Passed on as a value: Qt reads the C++ QQuickLabsPlatformIcon, which
      stays Python's own.
    """
    #  QQuickLabsPlatformIcon::QQuickLabsPlatformIcon(const
    #      QQuickLabsPlatformIcon &other)
    self._noteCreation(QQuickLabsPlatformIcon, lambda: Rituals.callFrom(
        'QtLabsPlatform', 'ritual_ZN22QQuickLabsPlatformIconC1ERKS_',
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
