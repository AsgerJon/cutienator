"""
QMimeType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmimetype.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QMimeTypePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMimeTypePrivate = WAIT['QMimeTypePrivate']


class QMimeType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeType: a plain Python object standing in front of
  one C++ QMimeType.

  C++ hands a QMimeType around as a copy, so every C++ QMimeType behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMimeType that has a ritual and that Python can call
  so far, 17 names in all: 'swap', 'isValid', 'isDefault', 'name', 'comment',
  'genericIconName', 'iconName', 'globPatterns', 'parentMimeTypes',
  'allAncestors', 'aliases', 'suffixes', 'preferredSuffix', 'inherits',
  'filterString', '__eq__', '__ne__'. It can be made from Python, in 3 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeType &QMimeType::operator=(const QMimeType &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QMimeType &QMimeType::operator=(QMimeType &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QMimeType::~QMimeType()': the destructor: Python removes its C++
    QMimeType by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 26 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QMimeType is created at the first use, not by 'QMimeType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeType back gives a copy the ritual made for
    Python, in a new cute QMimeType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeType'

  #  Qt's '~QMimeType()'. Naming it makes this a value class: Python owns
  #  every C++ QMimeType behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMimeTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMimeType::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#isValid
    """
    #  bool QMimeType::isValid() const
    return self.uglySide.call('ritual_ZNK9QMimeType7isValidEv')

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QMimeType::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#isDefault
    """
    #  bool QMimeType::isDefault() const
    return self.uglySide.call('ritual_ZNK9QMimeType9isDefaultEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QMimeType::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::name() const
    return self.uglySide.call('ritual_ZNK9QMimeType4nameEv')

  def comment(self) -> str:
    """
    Calls Qt's 'QString QMimeType::comment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#comment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::comment() const
    return self.uglySide.call('ritual_ZNK9QMimeType7commentEv')

  def genericIconName(self) -> str:
    """
    Calls Qt's 'QString QMimeType::genericIconName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#genericIconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::genericIconName() const
    return self.uglySide.call('ritual_ZNK9QMimeType15genericIconNameEv')

  def iconName(self) -> str:
    """
    Calls Qt's 'QString QMimeType::iconName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#iconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::iconName() const
    return self.uglySide.call('ritual_ZNK9QMimeType8iconNameEv')

  def globPatterns(self) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeType::globPatterns() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#globPatterns

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeType::globPatterns() const
    address = self.uglySide.call('ritual_ZNK9QMimeType12globPatternsEv')
    return QStringList._cuteOwning(address)

  def parentMimeTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeType::parentMimeTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#parentMimeTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeType::parentMimeTypes() const
    address = self.uglySide.call('ritual_ZNK9QMimeType15parentMimeTypesEv')
    return QStringList._cuteOwning(address)

  def allAncestors(self) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeType::allAncestors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#allAncestors

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeType::allAncestors() const
    address = self.uglySide.call('ritual_ZNK9QMimeType12allAncestorsEv')
    return QStringList._cuteOwning(address)

  def aliases(self) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeType::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#aliases

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeType::aliases() const
    address = self.uglySide.call('ritual_ZNK9QMimeType7aliasesEv')
    return QStringList._cuteOwning(address)

  def suffixes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeType::suffixes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#suffixes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeType::suffixes() const
    address = self.uglySide.call('ritual_ZNK9QMimeType8suffixesEv')
    return QStringList._cuteOwning(address)

  def preferredSuffix(self) -> str:
    """
    Calls Qt's 'QString QMimeType::preferredSuffix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#preferredSuffix

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::preferredSuffix() const
    return self.uglySide.call('ritual_ZNK9QMimeType15preferredSuffixEv')

  @overload(str)
  def inherits(self, mimeTypeName: str) -> bool:
    """
    Calls Qt's 'bool QMimeType::inherits(const QString &mimeTypeName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#inherits

    Parameters
    ----------

    mimeTypeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeType::inherits(const QString &mimeTypeName) const
    return self.uglySide.call(
        'ritual_ZNK9QMimeType8inheritsERK7QString', mimeTypeName,
    )

  def filterString(self) -> str:
    """
    Calls Qt's 'QString QMimeType::filterString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#filterString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeType::filterString() const
    return self.uglySide.call('ritual_ZNK9QMimeType12filterStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeType:
    """
    Gives a new QMimeType made by Qt's copy constructor: a C++ QMimeType of
    its own, which Python owns, holding what this one holds.
    """
    return QMimeType(self)

  def __deepcopy__(self, memo: dict) -> QMimeType:
    """As '__copy__': C++ copies a QMimeType whole."""
    return QMimeType(self)

  @overload(THIS)
  def __eq__(self, rhs: QMimeType) -> bool:
    """
    Calls Qt's 'bool operator==(const QMimeType &lhs, const QMimeType &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#operator==

    Parameters
    ----------

    rhs : QMimeType
      Passed on as a value: Qt reads the C++ QMimeType, which stays Python's
      own.
    """
    #  bool operator==(const QMimeType &lhs, const QMimeType &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QMimeTypeS1_',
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
  def __ne__(self, rhs: QMimeType) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMimeType &lhs, const QMimeType &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#operator!=

    Parameters
    ----------

    rhs : QMimeType
      Passed on as a value: Qt reads the C++ QMimeType, which stays Python's
      own.
    """
    #  bool operator!=(const QMimeType &lhs, const QMimeType &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QMimeTypeS1_',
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
    Notes what was given, for Qt's 'QMimeType::QMimeType()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#QMimeType
    """
    #  QMimeType::QMimeType()
    self._noteCreation(QMimeType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMimeTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMimeType) -> None:
    """
    Notes what was given, for Qt's 'QMimeType::QMimeType(const QMimeType
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#QMimeType

    Parameters
    ----------

    other : QMimeType
      Passed on as a value: Qt reads the C++ QMimeType, which stays Python's
      own.
    """
    #  QMimeType::QMimeType(const QMimeType &other)
    self._noteCreation(QMimeType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMimeTypeC1ERKS_', self._valueOf(other),
    ))

  @overload(QMimeTypePrivate)
  def __init__(self, dd: QMimeTypePrivate) -> None:
    """
    Notes what was given, for Qt's 'QMimeType::QMimeType(const
    QMimeTypePrivate &dd)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#QMimeType

    Parameters
    ----------

    dd : QMimeTypePrivate
      Passed on as a value: Qt reads the C++ QMimeTypePrivate, which stays
      Python's own.
    """
    #  QMimeType::QMimeType(const QMimeTypePrivate &dd)
    self._noteCreation(QMimeType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMimeTypeC1ERK16QMimeTypePrivate',
        self._valueOf(dd),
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

  @overload(THIS)
  def swap(self, other: QMimeType) -> None:
    """
    Calls Qt's 'void QMimeType::swap(QMimeType &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimetype.html#swap

    Parameters
    ----------

    other : QMimeType
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeType::swap(QMimeType &other)
    self.uglySide.call(
        'ritual_ZN9QMimeType4swapERS_', self._addressOf(other),
    )


#  Qt's 'QList<QMimeType>': the list of QMimeType, which 'QList[QMimeType]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QMimeType.
QList.createSpecialization(
    QMimeType, 'value',
    make='ritual_list_make_QMimeType',
    add='ritual_list_add_QMimeType',
    size='ritual_list_size_QMimeType',
    at='ritual_list_at_QMimeType',
    drop='ritual_list_drop_QMimeType',
)
