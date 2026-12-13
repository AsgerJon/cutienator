"""
QCommandLineOption binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcommandlineoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals
from . import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QCommandLineOption(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCommandLineOption: a plain Python object standing in
  front of one C++ QCommandLineOption.

  C++ hands a QCommandLineOption around as a copy, so every C++
  QCommandLineOption behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCommandLineOption that has a ritual and that Python
  can call so far, 11 names in all: 'swap', 'names', 'setValueName',
  'valueName', 'setDescription', 'description', 'setDefaultValue',
  'setDefaultValues', 'defaultValues', 'flags', 'setFlags'. It can be made
  from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCommandLineOption::~QCommandLineOption()': the destructor: Python
    removes its C++ QCommandLineOption by it, and has no other use for it.
  - Qt's 'QCommandLineOption &QCommandLineOption::operator=(const
    QCommandLineOption &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QCommandLineOption
    &QCommandLineOption::operator=(QCommandLineOption &&other)': assignment:
    Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QCommandLineOption is created by 'QCommandLineOption(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCommandLineOption back gives a copy the ritual made
    for Python, in a new cute QCommandLineOption.
  """

  #  The enums Qt writes inside QCommandLineOption, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QCommandLineOption::Flag' of Qt, with the 3 names Qt
    gives in it. Qt names the type of its combinations
    'QCommandLineOption::Flags'.
    """

    HiddenFromHelp = 0x1
    ShortOptionStyle = 0x2
    IgnoreOptionsAfter = 0x4

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCommandLineOption'

  #  Qt's '~QCommandLineOption()'. Naming it makes this a value class: Python
  #  owns every C++ QCommandLineOption behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QCommandLineOptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def names(self) -> QStringList:
    """
    Calls Qt's 'QStringList QCommandLineOption::names() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommandlineoption.html#names

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCommandLineOption::names() const
    address = self.uglySide.call('ritual_ZNK18QCommandLineOption5namesEv')
    return QStringList._cuteOwning(address)

  def valueName(self) -> str:
    """
    Calls Qt's 'QString QCommandLineOption::valueName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommandlineoption.html#valueName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCommandLineOption::valueName() const
    return self.uglySide.call('ritual_ZNK18QCommandLineOption9valueNameEv')

  def description(self) -> str:
    """
    Calls Qt's 'QString QCommandLineOption::description() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#description

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCommandLineOption::description() const
    return self.uglySide.call(
        'ritual_ZNK18QCommandLineOption11descriptionEv',
    )

  def defaultValues(self) -> QStringList:
    """
    Calls Qt's 'QStringList QCommandLineOption::defaultValues() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#defaultValues

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QCommandLineOption::defaultValues() const
    address = self.uglySide.call(
        'ritual_ZNK18QCommandLineOption13defaultValuesEv',
    )
    return QStringList._cuteOwning(address)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QCommandLineOption::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcommandlineoption.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QCommandLineOption::flags() const
    return QCommandLineOption.Flags(self.uglySide.call(
        'ritual_ZNK18QCommandLineOption5flagsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setValueName(self, name: str) -> None:
    """
    Calls Qt's 'void QCommandLineOption::setValueName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#setValueName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCommandLineOption::setValueName(const QString &name)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption12setValueNameERK7QString', name,
    )

  @overload(str)
  def setDescription(self, description: str) -> None:
    """
    Calls Qt's 'void QCommandLineOption::setDescription(const QString
    &description)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#setDescription

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCommandLineOption::setDescription(const QString &description)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption14setDescriptionERK7QString',
        description,
    )

  @overload(str)
  def setDefaultValue(self, defaultValue: str) -> None:
    """
    Calls Qt's 'void QCommandLineOption::setDefaultValue(const QString
    &defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#setDefaultValue

    Parameters
    ----------

    defaultValue : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QCommandLineOption::setDefaultValue(const QString &defaultValue)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption15setDefaultValueERK7QString',
        defaultValue,
    )

  @overload(QStringList)
  def setDefaultValues(self, defaultValues: QStringList) -> None:
    """
    Calls Qt's 'void QCommandLineOption::setDefaultValues(const QStringList
    &defaultValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#setDefaultValues

    Parameters
    ----------

    defaultValues : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCommandLineOption::setDefaultValues(const QStringList
    #      &defaultValues)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption16setDefaultValuesERK5QListI7QStringE',
        self._valueOf(defaultValues),
    )

  @overload(Flags)
  def setFlags(self, aflags: Flags) -> None:
    """
    Calls Qt's 'void QCommandLineOption::setFlags(Flags aflags)'.

    Qt's own words: https://doc.qt.io/qt-6/qcommandlineoption.html#setFlags

    Parameters
    ----------

    aflags : Flags
      Passed on as its number.
    """
    #  void QCommandLineOption::setFlags(Flags aflags)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption8setFlagsE6QFlagsINS_4FlagEE',
        aflags.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCommandLineOption:
    """
    Gives a new QCommandLineOption made by Qt's copy constructor: a C++
    QCommandLineOption of its own, which Python owns, holding what this one
    holds.
    """
    return QCommandLineOption(self)

  def __deepcopy__(self, memo: dict) -> QCommandLineOption:
    """As '__copy__': C++ copies a QCommandLineOption whole."""
    return QCommandLineOption(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's
    'QCommandLineOption::QCommandLineOption(const QString &name)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#QCommandLineOption

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QCommandLineOption::QCommandLineOption(const QString &name)
    self._noteCreation(QCommandLineOption, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCommandLineOptionC1ERK7QString', name,
    ))

  @overload(QStringList)
  def __init__(self, names: QStringList) -> None:
    """
    Calls Qt's 'QCommandLineOption::QCommandLineOption(const QStringList
    &names)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#QCommandLineOption

    Parameters
    ----------

    names : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QCommandLineOption::QCommandLineOption(const QStringList &names)
    self._noteCreation(QCommandLineOption, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCommandLineOptionC1ERK5QListI7QStringE',
        self._valueOf(names),
    ))
    self._getUglySide()

  @overload(str, str)
  @overload(str, str, str)
  @overload(str, str, str, str)
  def __init__(
      self,
      name: str,
      description: str,
      valueName: Optional[str] = None,
      defaultValue: Optional[str] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCommandLineOption::QCommandLineOption(const QString &name, const
    QString &description, const QString &valueName, const QString
    &defaultValue)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#QCommandLineOption

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    description : str
      Passed on as it is: a QString is made of it for the call.

    valueName : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    defaultValue : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  QCommandLineOption::QCommandLineOption(const QString &name, const
    #      QString &description, const QString &valueName, const QString
    #      &defaultValue)
    self._noteCreation(QCommandLineOption, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCommandLineOptionC1ERK7QStringS2_S2_S2_',
        name, description, valueName, defaultValue,
    ))

  @overload(QStringList, str)
  @overload(QStringList, str, str)
  @overload(QStringList, str, str, str)
  def __init__(
      self,
      names: QStringList,
      description: str,
      valueName: Optional[str] = None,
      defaultValue: Optional[str] = None,
  ) -> None:
    """
    Calls Qt's 'QCommandLineOption::QCommandLineOption(const QStringList
    &names, const QString &description, const QString &valueName, const
    QString &defaultValue)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#QCommandLineOption

    Parameters
    ----------

    names : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    description : str
      Passed on as it is: a QString is made of it for the call.

    valueName : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    defaultValue : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  QCommandLineOption::QCommandLineOption(const QStringList &names, const
    #      QString &description, const QString &valueName, const QString
    #      &defaultValue)
    self._noteCreation(QCommandLineOption, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCommandLineOptionC1ERK5QListI7QStringERKS1_S6_S6_',
        self._valueOf(names), description, valueName, defaultValue,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QCommandLineOption) -> None:
    """
    Calls Qt's 'QCommandLineOption::QCommandLineOption(const
    QCommandLineOption &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcommandlineoption.html#QCommandLineOption

    Parameters
    ----------

    other : QCommandLineOption
      Passed on as a value: Qt reads the C++ QCommandLineOption, which stays
      Python's own.
    """
    #  QCommandLineOption::QCommandLineOption(const QCommandLineOption
    #      &other)
    self._noteCreation(QCommandLineOption, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCommandLineOptionC1ERKS_',
        self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QCommandLineOption) -> None:
    """
    Calls Qt's 'void QCommandLineOption::swap(QCommandLineOption &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcommandlineoption.html#swap

    Parameters
    ----------

    other : QCommandLineOption
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCommandLineOption::swap(QCommandLineOption &other)
    self.uglySide.call(
        'ritual_ZN18QCommandLineOption4swapERS_', self._addressOf(other),
    )


#  Qt's 'QList<QCommandLineOption>': the list of QCommandLineOption, which
#  'QList[QCommandLineOption]' gives. It is made here, so that there is one
#  as soon as there can be a QCommandLineOption.
QList.createSpecialization(
    QCommandLineOption, 'value',
    make='ritual_list_make_QCommandLineOption',
    add='ritual_list_add_QCommandLineOption',
    size='ritual_list_size_QCommandLineOption',
    at='ritual_list_at_QCommandLineOption',
    drop='ritual_list_drop_QCommandLineOption',
)
