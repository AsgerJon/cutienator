"""
QXmlStreamNamespaceDeclaration binding of the Qt C++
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


class QXmlStreamNamespaceDeclaration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlStreamNamespaceDeclaration: a plain Python object
  standing in front of one C++ QXmlStreamNamespaceDeclaration.

  C++ hands a QXmlStreamNamespaceDeclaration around as a copy, so every C++
  QXmlStreamNamespaceDeclaration behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QXmlStreamNamespaceDeclaration that has a ritual and
  that Python can call so far, 4 names in all: 'prefix', 'namespaceUri',
  '__eq__', '__ne__'. It can be made from Python, in 3 ways; see '__init__'.
  The data members of Qt's QXmlStreamNamespaceDeclaration that Python can
  read are attributes, 2 in all: 'm_prefix', 'm_namespaceUri'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlStreamNamespaceDeclaration::~QXmlStreamNamespaceDeclaration()':
    the destructor: Python removes its C++ QXmlStreamNamespaceDeclaration by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QXmlStreamNamespaceDeclaration is created at the first use, not
    by 'QXmlStreamNamespaceDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlStreamNamespaceDeclaration back gives a copy the
    ritual made for Python, in a new cute QXmlStreamNamespaceDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlStreamNamespaceDeclaration'

  #  Qt's '~QXmlStreamNamespaceDeclaration()'. Naming it makes this a value
  #  class: Python owns every C++ QXmlStreamNamespaceDeclaration behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QXmlStreamNamespaceDeclarationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlStreamNamespaceDeclaration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_prefix = Field()
  m_namespaceUri = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_prefix.GET
  def _getM_prefix(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamNamespaceDeclaration::m_prefix' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamNamespaceDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamNamespaceDeclaration::m_prefix
    address = self.uglySide.call(
        'ritual_get_30QXmlStreamNamespaceDeclaration8m_prefix',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  @m_namespaceUri.GET
  def _getM_namespaceUri(self) -> QtPrivate.QXmlString:
    """
    Reads Qt's data member 'QtPrivate::QXmlString
    QXmlStreamNamespaceDeclaration::m_namespaceUri' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QXmlStreamNamespaceDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member QtPrivate::QXmlString
    #      QXmlStreamNamespaceDeclaration::m_namespaceUri
    address = self.uglySide.call(
        'ritual_get_30QXmlStreamNamespaceDeclaration14m_namespaceUri',
    )
    return QtPrivate.QXmlString._cuteInside(address, self)

  def prefix(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamNamespaceDeclaration::prefix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html#prefix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamNamespaceDeclaration::prefix() const
    return self.uglySide.call(
        'ritual_ZNK30QXmlStreamNamespaceDeclaration6prefixEv',
    )

  def namespaceUri(self) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamNamespaceDeclaration::namespaceUri()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html#namespaceUri

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamNamespaceDeclaration::namespaceUri() const
    return self.uglySide.call(
        'ritual_ZNK30QXmlStreamNamespaceDeclaration12namespaceUriEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_prefix.SET
  def _setM_prefix(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamNamespaceDeclaration::m_prefix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_prefix', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamNamespaceDeclaration::m_prefix
    self.uglySide.call(
        'ritual_set_30QXmlStreamNamespaceDeclaration8m_prefix',
        self._valueOf(value),
    )

  @m_namespaceUri.SET
  def _setM_namespaceUri(self, value: QtPrivate.QXmlString) -> None:
    """
    Writes Qt's data member 'QtPrivate::QXmlString
    QXmlStreamNamespaceDeclaration::m_namespaceUri'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.QXmlString):
      raise TypeException('m_namespaceUri', value, QtPrivate.QXmlString)
    #  writes the data member QtPrivate::QXmlString
    #      QXmlStreamNamespaceDeclaration::m_namespaceUri
    self.uglySide.call(
        'ritual_set_30QXmlStreamNamespaceDeclaration14m_namespaceUri',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXmlStreamNamespaceDeclaration:
    """
    Gives a new QXmlStreamNamespaceDeclaration made by Qt's copy constructor:
    a C++ QXmlStreamNamespaceDeclaration of its own, which Python owns,
    holding what this one holds.
    """
    return QXmlStreamNamespaceDeclaration(self)

  def __deepcopy__(self, memo: dict) -> QXmlStreamNamespaceDeclaration:
    """As '__copy__': C++ copies a QXmlStreamNamespaceDeclaration whole."""
    return QXmlStreamNamespaceDeclaration(self)

  @overload(THIS)
  def __eq__(self, rhs: QXmlStreamNamespaceDeclaration) -> bool:
    """
    Calls Qt's 'bool operator==(const QXmlStreamNamespaceDeclaration &lhs,
    const QXmlStreamNamespaceDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html#operator==

    Parameters
    ----------

    rhs : QXmlStreamNamespaceDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNamespaceDeclaration,
      which stays Python's own.
    """
    #  bool operator==(const QXmlStreamNamespaceDeclaration &lhs, const
    #      QXmlStreamNamespaceDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK30QXmlStreamNamespaceDeclarationS1_',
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
  def __ne__(self, rhs: QXmlStreamNamespaceDeclaration) -> bool:
    """
    Calls Qt's 'bool operator!=(const QXmlStreamNamespaceDeclaration &lhs,
    const QXmlStreamNamespaceDeclaration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html#operator!=

    Parameters
    ----------

    rhs : QXmlStreamNamespaceDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNamespaceDeclaration,
      which stays Python's own.
    """
    #  bool operator!=(const QXmlStreamNamespaceDeclaration &lhs, const
    #      QXmlStreamNamespaceDeclaration &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK30QXmlStreamNamespaceDeclarationS1_',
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
    'QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html
    """
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration()
    self._noteCreation(
        QXmlStreamNamespaceDeclaration, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN30QXmlStreamNamespaceDeclarationC1Ev',
        ))

  @overload(str, str)
  def __init__(self, prefix: str, namespaceUri: str) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    QString &prefix, const QString &namespaceUri)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    namespaceUri : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QString &prefix, const QString &namespaceUri)
    self._noteCreation(
        QXmlStreamNamespaceDeclaration, lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN30QXmlStreamNamespaceDeclarationC1ERK7QStringS2_',
            prefix, namespaceUri,
        ))

  @overload(THIS)
  def __init__(self, other: QXmlStreamNamespaceDeclaration) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    QXmlStreamNamespaceDeclaration &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamnamespacedeclaration.html

    Parameters
    ----------

    other : QXmlStreamNamespaceDeclaration
      Passed on as a value: Qt reads the C++ QXmlStreamNamespaceDeclaration,
      which stays Python's own.
    """
    #  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
    #      QXmlStreamNamespaceDeclaration &other)
    self._noteCreation(
        QXmlStreamNamespaceDeclaration, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN30QXmlStreamNamespaceDeclarationC1ERKS_',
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


#  Qt's 'QList<QXmlStreamNamespaceDeclaration>': the list of
#  QXmlStreamNamespaceDeclaration, which
#  'QList[QXmlStreamNamespaceDeclaration]' gives. It is made here, so that
#  there is one as soon as there can be a QXmlStreamNamespaceDeclaration. Qt
#  has a name of its own for it.
QXmlStreamNamespaceDeclarations = QList.createSpecialization(
    QXmlStreamNamespaceDeclaration, 'value',
    name='QXmlStreamNamespaceDeclarations',
    make='ritual_list_make_QXmlStreamNamespaceDeclaration',
    add='ritual_list_add_QXmlStreamNamespaceDeclaration',
    size='ritual_list_size_QXmlStreamNamespaceDeclaration',
    at='ritual_list_at_QXmlStreamNamespaceDeclaration',
    drop='ritual_list_drop_QXmlStreamNamespaceDeclaration',
)
