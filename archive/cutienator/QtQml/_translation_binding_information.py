"""
TranslationBindingInformation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldebugserviceinterfaces_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means TranslationBindingInformation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TranslationBindingInformation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's TranslationBindingInformation: a plain Python object
  standing in front of one C++ TranslationBindingInformation.

  C++ hands a TranslationBindingInformation around as a copy, so every C++
  TranslationBindingInformation behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's TranslationBindingInformation yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  TranslationBindingInformation that Python can read are attributes, 5 in
  all: 'scopeObject', 'propertyName', 'translation', 'line', 'column'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const TranslationBindingInformation
    TranslationBindingInformation::create(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QV4::CompiledData::Binding *binding, QObject *scopeObject,
    QQmlRefPointer<QQmlContextData> ctxt)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'TranslationBindingInformation::~TranslationBindingInformation()':
    the destructor: Python removes its C++ TranslationBindingInformation by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ TranslationBindingInformation is created at the first use, not by
    'TranslationBindingInformation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a TranslationBindingInformation back gives a copy the
    ritual made for Python, in a new cute TranslationBindingInformation.
  - Each name of Qt's TranslationBindingInformation that has no cute function
    yet, 'create', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TranslationBindingInformation'

  #  Qt's '~TranslationBindingInformation()'. Naming it makes this a value
  #  class: Python owns every C++ TranslationBindingInformation behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29TranslationBindingInformationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's TranslationBindingInformation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  scopeObject = Field()
  propertyName = Field()
  translation = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scopeObject.GET
  def _getScopeObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    TranslationBindingInformation::scopeObject'.
    """
    #  reads the data member QObject *
    #      TranslationBindingInformation::scopeObject
    address = self.uglySide.call(
        'ritual_get_29TranslationBindingInformation11scopeObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @propertyName.GET
  def _getPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString
    TranslationBindingInformation::propertyName'.
    """
    #  reads the data member QString
    #      TranslationBindingInformation::propertyName
    return self.uglySide.call(
        'ritual_get_29TranslationBindingInformation12propertyName',
    )

  @translation.GET
  def _getTranslation(self) -> QQmlTranslation:
    """
    Reads Qt's data member 'QQmlTranslation
    TranslationBindingInformation::translation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    TranslationBindingInformation. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQmlTranslation
    #      TranslationBindingInformation::translation
    address = self.uglySide.call(
        'ritual_get_29TranslationBindingInformation11translation',
    )
    from . import QQmlTranslation
    return QQmlTranslation._cuteInside(address, self)

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'quint32 TranslationBindingInformation::line'.
    """
    #  reads the data member quint32 TranslationBindingInformation::line
    return self.uglySide.call(
        'ritual_get_29TranslationBindingInformation4line',
    )

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'quint32 TranslationBindingInformation::column'.
    """
    #  reads the data member quint32 TranslationBindingInformation::column
    return self.uglySide.call(
        'ritual_get_29TranslationBindingInformation6column',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @scopeObject.SET
  def _setScopeObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    TranslationBindingInformation::scopeObject'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('scopeObject', value, QObject, NoneType)
    #  writes the data member QObject *
    #      TranslationBindingInformation::scopeObject
    self.uglySide.call(
        'ritual_set_29TranslationBindingInformation11scopeObject',
        self._addressOf(value, 'QObject'),
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    TranslationBindingInformation::propertyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member QString
    #      TranslationBindingInformation::propertyName
    self.uglySide.call(
        'ritual_set_29TranslationBindingInformation12propertyName', value,
    )

  @translation.SET
  def _setTranslation(self, value: QQmlTranslation) -> None:
    """
    Writes Qt's data member 'QQmlTranslation
    TranslationBindingInformation::translation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlTranslation
    if not isinstance(value, QQmlTranslation):
      raise TypeException('translation', value, QQmlTranslation)
    #  writes the data member QQmlTranslation
    #      TranslationBindingInformation::translation
    self.uglySide.call(
        'ritual_set_29TranslationBindingInformation11translation',
        self._valueOf(value),
    )

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 TranslationBindingInformation::line'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member quint32 TranslationBindingInformation::line
    self.uglySide.call(
        'ritual_set_29TranslationBindingInformation4line', value,
    )

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 TranslationBindingInformation::column'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member quint32 TranslationBindingInformation::column
    self.uglySide.call(
        'ritual_set_29TranslationBindingInformation6column', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TranslationBindingInformation:
    """
    Gives a new TranslationBindingInformation made by Qt's copy constructor:
    a C++ TranslationBindingInformation of its own, which Python owns,
    holding what this one holds.
    """
    return TranslationBindingInformation(self)

  def __deepcopy__(self, memo: dict) -> TranslationBindingInformation:
    """As '__copy__': C++ copies a TranslationBindingInformation whole."""
    return TranslationBindingInformation(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'TranslationBindingInformation::TranslationBindingInformation()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/translationbindinginformation.html
    """
    #  TranslationBindingInformation::TranslationBindingInformation()
    self._noteCreation(
        TranslationBindingInformation, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN29TranslationBindingInformationC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: TranslationBindingInformation) -> None:
    """
    Notes what was given, for Qt's
    'TranslationBindingInformation::TranslationBindingInformation(const
    TranslationBindingInformation &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/translationbindinginformation.html

    Parameters
    ----------

    other : TranslationBindingInformation
      Passed on as a value: Qt reads the C++ TranslationBindingInformation,
      which stays Python's own.
    """
    #  TranslationBindingInformation::TranslationBindingInformation(const
    #      TranslationBindingInformation &other)
    self._noteCreation(
        TranslationBindingInformation, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN29TranslationBindingInformationC1ERKS_',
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

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'const TranslationBindingInformation
    TranslationBindingInformation::create(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QV4::CompiledData::Binding *binding, QObject *scopeObject,
    QQmlRefPointer<QQmlContextData> ctxt)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'TranslationBindingInformation.create' has no cute function yet. "
        "Qt's 'const TranslationBindingInformation "
        "TranslationBindingInformation::create(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, "
        "const QV4::CompiledData::Binding *binding, QObject *scopeObject, "
        "QQmlRefPointer<QQmlContextData> ctxt)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")
