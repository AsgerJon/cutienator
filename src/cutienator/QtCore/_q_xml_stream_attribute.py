"""
QXmlStreamAttribute binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class QXmlStreamAttribute(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlStreamAttribute: a plain Python object standing
  in front of one C++ QXmlStreamAttribute.

  C++ hands a QXmlStreamAttribute around as a copy, so every C++
  QXmlStreamAttribute behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QXmlStreamAttribute that has a ritual and that
  Python can call so far, 8 names in all: 'namespaceUri', 'name',
  'qualifiedName', 'prefix', 'value', 'isDefault', '__eq__', '__ne__'. It can
  be made from Python, in 4 ways; see '__init__'. The data members of Qt's
  QXmlStreamAttribute that Python can read are attributes, 5 in all:
  'm_name', 'm_namespaceUri', 'm_qualifiedName', 'm_value', 'm_isDefault';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlStreamAttribute::~QXmlStreamAttribute()': the destructor:
    Python removes its C++ QXmlStreamAttribute by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QXmlStreamAttribute is created at the first use, not by
    'QXmlStreamAttribute(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlStreamAttribute back gives a copy the ritual made
    for Python, in a new cute QXmlStreamAttribute.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlStreamAttribute'

  #  Qt's '~QXmlStreamAttribute()'. Naming it makes this a value class:
  #  Python owns every C++ QXmlStreamAttribute behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QXmlStreamAttributeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlStreamAttribute, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_namespaceUri = Field()
  m_qualifiedName = Field()
  m_value = Field()
  m_isDefault = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_name' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamAttribute. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_name
    address = self.uglySide.call('ritual_get_19QXmlStreamAttribute6m_name')
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_namespaceUri.GET
  def _getM_namespaceUri(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_namespaceUri' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamAttribute. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_namespaceUri
    address = self.uglySide.call(
        'ritual_get_19QXmlStreamAttribute14m_namespaceUri',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_qualifiedName.GET
  def _getM_qualifiedName(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_qualifiedName' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamAttribute. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_qualifiedName
    address = self.uglySide.call(
        'ritual_get_19QXmlStreamAttribute15m_qualifiedName',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_value.GET
  def _getM_value(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_value' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamAttribute. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_value
    address = self.uglySide.call('ritual_get_19QXmlStreamAttribute7m_value')
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_isDefault.GET
  def _getM_isDefault(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamAttribute::m_isDefault'.
    """
    #  reads the data member uint QXmlStreamAttribute::m_isDefault
    return self.uglySide.call(
        'ritual_get_19QXmlStreamAttribute11m_isDefault',
    )

  def namespaceUri(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttribute::namespaceUri() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#namespaceUri

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttribute::namespaceUri() const
    return self.uglySide.call(
        'ritual_ZNK19QXmlStreamAttribute12namespaceUriEv',
    )

  def name(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttribute::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattribute.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttribute::name() const
    return self.uglySide.call('ritual_ZNK19QXmlStreamAttribute4nameEv')

  def qualifiedName(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttribute::qualifiedName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#qualifiedName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttribute::qualifiedName() const
    return self.uglySide.call(
        'ritual_ZNK19QXmlStreamAttribute13qualifiedNameEv',
    )

  def prefix(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttribute::prefix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattribute.html#prefix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttribute::prefix() const
    return self.uglySide.call('ritual_ZNK19QXmlStreamAttribute6prefixEv')

  def value(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttribute::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattribute.html#value

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttribute::value() const
    return self.uglySide.call('ritual_ZNK19QXmlStreamAttribute5valueEv')

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QXmlStreamAttribute::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattribute.html#isDefault
    """
    #  bool QXmlStreamAttribute::isDefault() const
    return self.uglySide.call('ritual_ZNK19QXmlStreamAttribute9isDefaultEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_name'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_name', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_name
    self.uglySide.call(
        'ritual_set_19QXmlStreamAttribute6m_name', self._valueOf(value),
    )

  @m_namespaceUri.SET
  def _setM_namespaceUri(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_namespaceUri'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_namespaceUri', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_namespaceUri
    self.uglySide.call(
        'ritual_set_19QXmlStreamAttribute14m_namespaceUri',
        self._valueOf(value),
    )

  @m_qualifiedName.SET
  def _setM_qualifiedName(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_qualifiedName'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_qualifiedName', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_qualifiedName
    self.uglySide.call(
        'ritual_set_19QXmlStreamAttribute15m_qualifiedName',
        self._valueOf(value),
    )

  @m_value.SET
  def _setM_value(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamAttribute::m_value'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_value', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamAttribute::m_value
    self.uglySide.call(
        'ritual_set_19QXmlStreamAttribute7m_value', self._valueOf(value),
    )

  @m_isDefault.SET
  def _setM_isDefault(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamAttribute::m_isDefault'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isDefault', value, int)
    #  writes the data member uint QXmlStreamAttribute::m_isDefault
    self.uglySide.call(
        'ritual_set_19QXmlStreamAttribute11m_isDefault', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXmlStreamAttribute:
    """
    Gives a new QXmlStreamAttribute made by Qt's copy constructor: a C++
    QXmlStreamAttribute of its own, which Python owns, holding what this one
    holds.
    """
    return QXmlStreamAttribute(self)

  def __deepcopy__(self, memo: dict) -> QXmlStreamAttribute:
    """As '__copy__': C++ copies a QXmlStreamAttribute whole."""
    return QXmlStreamAttribute(self)

  @overload(THIS)
  def __eq__(self, rhs: QXmlStreamAttribute) -> bool:
    """
    Calls Qt's 'bool operator==(const QXmlStreamAttribute &lhs, const
    QXmlStreamAttribute &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#operator==

    Parameters
    ----------

    rhs : QXmlStreamAttribute
      Passed on as a value: Qt reads the C++ QXmlStreamAttribute, which stays
      Python's own.
    """
    #  bool operator==(const QXmlStreamAttribute &lhs, const
    #      QXmlStreamAttribute &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK19QXmlStreamAttributeS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QXmlStreamAttribute) -> bool:
    """
    Calls Qt's 'bool operator!=(const QXmlStreamAttribute &lhs, const
    QXmlStreamAttribute &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#operator!=

    Parameters
    ----------

    rhs : QXmlStreamAttribute
      Passed on as a value: Qt reads the C++ QXmlStreamAttribute, which stays
      Python's own.
    """
    #  bool operator!=(const QXmlStreamAttribute &lhs, const
    #      QXmlStreamAttribute &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK19QXmlStreamAttributeS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
    'QXmlStreamAttribute::QXmlStreamAttribute()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#QXmlStreamAttribute
    """
    #  QXmlStreamAttribute::QXmlStreamAttribute()
    self._noteCreation(QXmlStreamAttribute, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QXmlStreamAttributeC1Ev',
    ))

  @overload(str, str)
  def __init__(self, qualifiedName: str, value: str) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamAttribute::QXmlStreamAttribute(const QString &qualifiedName,
    const QString &value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#QXmlStreamAttribute

    Parameters
    ----------

    qualifiedName : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QString &qualifiedName,
    #      const QString &value)
    self._noteCreation(QXmlStreamAttribute, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QXmlStreamAttributeC1ERK7QStringS2_',
        qualifiedName, value,
    ))

  @overload(str, str, str)
  def __init__(self, namespaceUri: str, name: str, value: str) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamAttribute::QXmlStreamAttribute(const QString &namespaceUri,
    const QString &name, const QString &value)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#QXmlStreamAttribute

    Parameters
    ----------

    namespaceUri : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QString &namespaceUri,
    #      const QString &name, const QString &value)
    self._noteCreation(QXmlStreamAttribute, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QXmlStreamAttributeC1ERK7QStringS2_S2_',
        namespaceUri, name, value,
    ))

  @overload(THIS)
  def __init__(self, other: QXmlStreamAttribute) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamAttribute::QXmlStreamAttribute(const QXmlStreamAttribute
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattribute.html#QXmlStreamAttribute

    Parameters
    ----------

    other : QXmlStreamAttribute
      Passed on as a value: Qt reads the C++ QXmlStreamAttribute, which stays
      Python's own.
    """
    #  QXmlStreamAttribute::QXmlStreamAttribute(const QXmlStreamAttribute
    #      &other)
    self._noteCreation(QXmlStreamAttribute, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QXmlStreamAttributeC1ERKS_',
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
