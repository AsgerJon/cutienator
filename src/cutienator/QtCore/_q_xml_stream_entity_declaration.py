"""
QXmlStreamEntityDeclaration binding of the Qt C++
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
from . import QList


class QXmlStreamEntityDeclaration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlStreamEntityDeclaration: a plain Python object
  standing in front of one C++ QXmlStreamEntityDeclaration.

  C++ hands a QXmlStreamEntityDeclaration around as a copy, so every C++
  QXmlStreamEntityDeclaration behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QXmlStreamEntityDeclaration that has a ritual and
  that Python can call so far, 7 names in all: 'name', 'notationName',
  'systemId', 'publicId', 'value', '__eq__', '__ne__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QXmlStreamEntityDeclaration that Python can read are attributes, 5 in all:
  'm_name', 'm_notationName', 'm_systemId', 'm_publicId', 'm_value'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlStreamEntityDeclaration::~QXmlStreamEntityDeclaration()': the
    destructor: Python removes its C++ QXmlStreamEntityDeclaration by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QXmlStreamEntityDeclaration is created at the first use, not by
    'QXmlStreamEntityDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlStreamEntityDeclaration back gives a copy the
    ritual made for Python, in a new cute QXmlStreamEntityDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlStreamEntityDeclaration'

  #  Qt's '~QXmlStreamEntityDeclaration()'. Naming it makes this a value
  #  class: Python owns every C++ QXmlStreamEntityDeclaration behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QXmlStreamEntityDeclarationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlStreamEntityDeclaration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_notationName = Field()
  m_systemId = Field()
  m_publicId = Field()
  m_value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_name' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamEntityDeclaration. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_name
    address = self.uglySide.call(
        'ritual_get_27QXmlStreamEntityDeclaration6m_name',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_notationName.GET
  def _getM_notationName(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_notationName' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QXmlStreamEntityDeclaration. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_notationName
    address = self.uglySide.call(
        'ritual_get_27QXmlStreamEntityDeclaration14m_notationName',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_systemId.GET
  def _getM_systemId(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_systemId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamEntityDeclaration. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_systemId
    address = self.uglySide.call(
        'ritual_get_27QXmlStreamEntityDeclaration10m_systemId',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_publicId.GET
  def _getM_publicId(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_publicId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamEntityDeclaration. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_publicId
    address = self.uglySide.call(
        'ritual_get_27QXmlStreamEntityDeclaration10m_publicId',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_value.GET
  def _getM_value(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_value' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamEntityDeclaration. It keeps this object alive while it is held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_value
    address = self.uglySide.call(
        'ritual_get_27QXmlStreamEntityDeclaration7m_value',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  def name(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamEntityDeclaration::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamEntityDeclaration::name() const
    return self.uglySide.call(
        'ritual_ZNK27QXmlStreamEntityDeclaration4nameEv',
    )

  def notationName(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamEntityDeclaration::notationName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#notationName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamEntityDeclaration::notationName() const
    return self.uglySide.call(
        'ritual_ZNK27QXmlStreamEntityDeclaration12notationNameEv',
    )

  def systemId(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamEntityDeclaration::systemId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#systemId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamEntityDeclaration::systemId() const
    return self.uglySide.call(
        'ritual_ZNK27QXmlStreamEntityDeclaration8systemIdEv',
    )

  def publicId(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamEntityDeclaration::publicId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#publicId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamEntityDeclaration::publicId() const
    return self.uglySide.call(
        'ritual_ZNK27QXmlStreamEntityDeclaration8publicIdEv',
    )

  def value(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamEntityDeclaration::value() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#value

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamEntityDeclaration::value() const
    return self.uglySide.call(
        'ritual_ZNK27QXmlStreamEntityDeclaration5valueEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_name'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_name', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_name
    self.uglySide.call(
        'ritual_set_27QXmlStreamEntityDeclaration6m_name',
        self._valueOf(value),
    )

  @m_notationName.SET
  def _setM_notationName(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_notationName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_notationName', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_notationName
    self.uglySide.call(
        'ritual_set_27QXmlStreamEntityDeclaration14m_notationName',
        self._valueOf(value),
    )

  @m_systemId.SET
  def _setM_systemId(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_systemId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_systemId', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_systemId
    self.uglySide.call(
        'ritual_set_27QXmlStreamEntityDeclaration10m_systemId',
        self._valueOf(value),
    )

  @m_publicId.SET
  def _setM_publicId(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_publicId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_publicId', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_publicId
    self.uglySide.call(
        'ritual_set_27QXmlStreamEntityDeclaration10m_publicId',
        self._valueOf(value),
    )

  @m_value.SET
  def _setM_value(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamEntityDeclaration::m_value'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_value', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamEntityDeclaration::m_value
    self.uglySide.call(
        'ritual_set_27QXmlStreamEntityDeclaration7m_value',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXmlStreamEntityDeclaration:
    """
    Gives a new QXmlStreamEntityDeclaration made by Qt's copy constructor: a
    C++ QXmlStreamEntityDeclaration of its own, which Python owns, holding
    what this one holds.
    """
    return QXmlStreamEntityDeclaration(self)

  def __deepcopy__(self, memo: dict) -> QXmlStreamEntityDeclaration:
    """As '__copy__': C++ copies a QXmlStreamEntityDeclaration whole."""
    return QXmlStreamEntityDeclaration(self)

  @overload(THIS)
  def __eq__(self, rhs: QXmlStreamEntityDeclaration) -> bool:
    """
    Calls Qt's 'bool operator==(const QXmlStreamEntityDeclaration &lhs, const
    QXmlStreamEntityDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#operator==

    Parameters
    ----------

    rhs : QXmlStreamEntityDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamEntityDeclaration,
      which stays Python's own.
    """
    #  bool operator==(const QXmlStreamEntityDeclaration &lhs, const
    #      QXmlStreamEntityDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK27QXmlStreamEntityDeclarationS1_',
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
  def __ne__(self, rhs: QXmlStreamEntityDeclaration) -> bool:
    """
    Calls Qt's 'bool operator!=(const QXmlStreamEntityDeclaration &lhs, const
    QXmlStreamEntityDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html#operator!=

    Parameters
    ----------

    rhs : QXmlStreamEntityDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamEntityDeclaration,
      which stays Python's own.
    """
    #  bool operator!=(const QXmlStreamEntityDeclaration &lhs, const
    #      QXmlStreamEntityDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK27QXmlStreamEntityDeclarationS1_',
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
    'QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html
    """
    #  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration()
    self._noteCreation(QXmlStreamEntityDeclaration, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QXmlStreamEntityDeclarationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QXmlStreamEntityDeclaration) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration(const
    QXmlStreamEntityDeclaration &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamentitydeclaration.html

    Parameters
    ----------

    other : QXmlStreamEntityDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamEntityDeclaration,
      which stays Python's own.
    """
    #  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration(const
    #      QXmlStreamEntityDeclaration &other)
    self._noteCreation(QXmlStreamEntityDeclaration, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN27QXmlStreamEntityDeclarationC1ERKS_',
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


#  Qt's 'QList<QXmlStreamEntityDeclaration>': the list of
#  QXmlStreamEntityDeclaration, which 'QList[QXmlStreamEntityDeclaration]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QXmlStreamEntityDeclaration. Qt has a name of its own for it.
QXmlStreamEntityDeclarations = QList.createSpecialization(
    QXmlStreamEntityDeclaration, 'value',
    name='QXmlStreamEntityDeclarations',
    make='ritual_list_make_QXmlStreamEntityDeclaration',
    add='ritual_list_add_QXmlStreamEntityDeclaration',
    size='ritual_list_size_QXmlStreamEntityDeclaration',
    at='ritual_list_at_QXmlStreamEntityDeclaration',
    drop='ritual_list_drop_QXmlStreamEntityDeclaration',
)
