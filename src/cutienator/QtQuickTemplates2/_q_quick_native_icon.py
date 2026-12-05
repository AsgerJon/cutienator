"""
QQuickNativeIcon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicknativeicon_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickNativeIcon to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class QQuickNativeIcon(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickNativeIcon: a plain Python object standing in
  front of one C++ QQuickNativeIcon.

  C++ hands a QQuickNativeIcon around as a copy, so every C++
  QQuickNativeIcon behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickNativeIcon that has a ritual and that Python
  can call so far, 8 names in all: 'source', 'setSource', 'name', 'setName',
  'isMask', 'setMask', '__eq__', '__ne__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQuickNativeIcon that Python
  can read are attributes, 3 in all: 'm_mask', 'm_source', 'm_name'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQuickNativeIcon::qt_qmlMarker_anonymous()': one of Qt's own
    inner workings.
  - Qt's 'QQuickNativeIcon::~QQuickNativeIcon()': the destructor: Python
    removes its C++ QQuickNativeIcon by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickNativeIcon is created at the first use, not by
    'QQuickNativeIcon(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickNativeIcon back gives a copy the ritual made
    for Python, in a new cute QQuickNativeIcon.
  """

  #  The enums Qt writes inside QQuickNativeIcon, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickNativeIcon::QmlIsAnonymous' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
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
  __qt_class__ = 'QQuickNativeIcon'

  #  Qt's '~QQuickNativeIcon()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickNativeIcon behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQuickNativeIconD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickNativeIcon, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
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
    Reads Qt's data member 'bool QQuickNativeIcon::m_mask'.
    """
    #  reads the data member bool QQuickNativeIcon::m_mask
    return self.uglySide.call('ritual_get_16QQuickNativeIcon6m_mask')

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickNativeIcon::m_source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickNativeIcon. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickNativeIcon::m_source
    address = self.uglySide.call('ritual_get_16QQuickNativeIcon8m_source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QQuickNativeIcon::m_name'.
    """
    #  reads the data member QString QQuickNativeIcon::m_name
    return self.uglySide.call('ritual_get_16QQuickNativeIcon6m_name')

  def source(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQuickNativeIcon::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#source

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQuickNativeIcon::source() const
    address = self.uglySide.call('ritual_ZNK16QQuickNativeIcon6sourceEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QQuickNativeIcon::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickNativeIcon::name() const
    return self.uglySide.call('ritual_ZNK16QQuickNativeIcon4nameEv')

  def isMask(self) -> bool:
    """
    Calls Qt's 'bool QQuickNativeIcon::isMask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#isMask
    """
    #  bool QQuickNativeIcon::isMask() const
    return self.uglySide.call('ritual_ZNK16QQuickNativeIcon6isMaskEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mask.SET
  def _setM_mask(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickNativeIcon::m_mask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mask', value, bool)
    #  writes the data member bool QQuickNativeIcon::m_mask
    self.uglySide.call('ritual_set_16QQuickNativeIcon6m_mask', value)

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickNativeIcon::m_source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl QQuickNativeIcon::m_source
    self.uglySide.call(
        'ritual_set_16QQuickNativeIcon8m_source', self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickNativeIcon::m_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QQuickNativeIcon::m_name
    self.uglySide.call('ritual_set_16QQuickNativeIcon6m_name', value)

  @overload(QUrl)
  def setSource(self, source: QUrl) -> None:
    """
    Calls Qt's 'void QQuickNativeIcon::setSource(const QUrl &source)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#setSource

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickNativeIcon::setSource(const QUrl &source)
    self.uglySide.call(
        'ritual_ZN16QQuickNativeIcon9setSourceERK4QUrl',
        self._valueOf(source),
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QQuickNativeIcon::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickNativeIcon::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN16QQuickNativeIcon7setNameERK7QString', name,
    )

  @overload(bool)
  def setMask(self, mask: bool) -> None:
    """
    Calls Qt's 'void QQuickNativeIcon::setMask(bool mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#setMask

    Parameters
    ----------

    mask : bool
      Passed on as it is.
    """
    #  void QQuickNativeIcon::setMask(bool mask)
    self.uglySide.call('ritual_ZN16QQuickNativeIcon7setMaskEb', mask)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickNativeIcon:
    """
    Gives a new QQuickNativeIcon made by Qt's copy constructor: a C++
    QQuickNativeIcon of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickNativeIcon(self)

  def __deepcopy__(self, memo: dict) -> QQuickNativeIcon:
    """As '__copy__': C++ copies a QQuickNativeIcon whole."""
    return QQuickNativeIcon(self)

  @overload(THIS)
  def __eq__(self, other: QQuickNativeIcon) -> bool:
    """
    Calls Qt's 'bool QQuickNativeIcon::operator==(const QQuickNativeIcon
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#operator==

    Parameters
    ----------

    other : QQuickNativeIcon
      Passed on as a value: Qt reads the C++ QQuickNativeIcon, which stays
      Python's own.
    """
    #  bool QQuickNativeIcon::operator==(const QQuickNativeIcon &other) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickNativeIconeqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QQuickNativeIcon) -> bool:
    """
    Calls Qt's 'bool QQuickNativeIcon::operator!=(const QQuickNativeIcon
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativeicon.html#operator!=

    Parameters
    ----------

    other : QQuickNativeIcon
      Passed on as a value: Qt reads the C++ QQuickNativeIcon, which stays
      Python's own.
    """
    #  bool QQuickNativeIcon::operator!=(const QQuickNativeIcon &other) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickNativeIconneERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QQuickNativeIcon::QQuickNativeIcon()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativeicon.html#QQuickNativeIcon
    """
    #  QQuickNativeIcon::QQuickNativeIcon()
    self._noteCreation(QQuickNativeIcon, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN16QQuickNativeIconC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickNativeIcon) -> None:
    """
    Notes what was given, for Qt's 'QQuickNativeIcon::QQuickNativeIcon(const
    QQuickNativeIcon &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativeicon.html#QQuickNativeIcon

    Parameters
    ----------

    other : QQuickNativeIcon
      Passed on as a value: Qt reads the C++ QQuickNativeIcon, which stays
      Python's own.
    """
    #  QQuickNativeIcon::QQuickNativeIcon(const QQuickNativeIcon &other)
    self._noteCreation(QQuickNativeIcon, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN16QQuickNativeIconC1ERKS_',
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
