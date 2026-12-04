"""
QQmlCustomParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlcustomparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlCustomParser to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QQmlError, QQmlTypeLoader

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlCustomParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlCustomParser: a plain Python object standing in
  front of one C++ QQmlCustomParser.

  What exists
  -----------

  Every function of Qt's QQmlCustomParser that has a ritual and that Python
  can call so far, 7 names in all: 'clearErrors', 'flags', 'errors', 'error',
  'evaluateEnum', 'resolveType', 'typeLoader'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQmlCustomParser that
  Python can read are attributes, 4 in all: 'exceptions', 'engine',
  'validator', 'm_flags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlCustomParser::~QQmlCustomParser()': the destructor: Python
    never removes a C++ QQmlCustomParser.
  - Qt's 'void QQmlCustomParser::verifyBindings(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0, const QList<const
    QV4::CompiledData::Binding *> &a1)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'void QQmlCustomParser::applyBindings(QObject *a0, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const QList<const
    QV4::CompiledData::Binding *> &a2)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ QQmlCustomParser is created at the first use, not by
    'QQmlCustomParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlCustomParser.
  - Each name of Qt's QQmlCustomParser that has no cute function yet,
    'applyBindings', 'verifyBindings', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlCustomParser, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QQmlCustomParser::Flag' of Qt, with the 3 names Qt gives
    in it. Qt names the type of its combinations 'QQmlCustomParser::Flags'.
    """

    NoFlag = 0x0
    AcceptsAttachedProperties = 0x1
    AcceptsSignalHandlers = 0x2

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlCustomParser'

  #  What C++ makes a QQmlCustomParser of, unasked, where a QQmlCustomParser
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlCustomParser is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlCustomParser.Flag',)

  #  A C++ QQmlCustomParser Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlCustomParser'

  #  The functions Qt calls itself that QQmlCustomParser is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'verifyBindings': (
          'void QQmlCustomParser::verifyBindings(const '
          'QQmlRefPointer<QV4::CompiledData::CompilationUnit> &, const '
          'QList<const QV4::CompiledData::Binding *> &)',
      ),
      'applyBindings': (
          'void QQmlCustomParser::applyBindings(QObject *, const '
          'QQmlRefPointer<QV4::ExecutableCompilationUnit> &, const '
          'QList<const QV4::CompiledData::Binding *> &)',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlCustomParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  exceptions = Field()
  engine = Field()
  validator = Field()
  m_flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exceptions.GET
  def _getExceptions(self) -> QList[QQmlError]:
    """
    Reads Qt's data member 'QList<QQmlError> QQmlCustomParser::exceptions' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlCustomParser. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQmlError> QQmlCustomParser::exceptions
    address = self.uglySide.call('ritual_get_16QQmlCustomParser10exceptions')
    from . import QQmlError
    return QList[QQmlError]._cuteInside(address, self)

  @engine.GET
  def _getEngine(self) -> Optional[QQmlEnginePrivate]:
    """
    Reads Qt's data member 'QQmlEnginePrivate * QQmlCustomParser::engine'.
    """
    #  reads the data member QQmlEnginePrivate * QQmlCustomParser::engine
    address = self.uglySide.call('ritual_get_16QQmlCustomParser6engine')
    from . import QQmlEnginePrivate
    return QQmlEnginePrivate._cuteAt(address)

  @validator.GET
  def _getValidator(self) -> Optional[QQmlPropertyValidator]:
    """
    Reads Qt's data member 'const QQmlPropertyValidator *
    QQmlCustomParser::validator'.
    """
    #  reads the data member const QQmlPropertyValidator *
    #      QQmlCustomParser::validator
    address = self.uglySide.call('ritual_get_16QQmlCustomParser9validator')
    from . import QQmlPropertyValidator
    return QQmlPropertyValidator._cuteAt(address)

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QQmlCustomParser::Flags
    QQmlCustomParser::m_flags'.
    """
    #  reads the data member Flags QQmlCustomParser::m_flags
    return QQmlCustomParser.Flags(self.uglySide.call(
        'ritual_get_16QQmlCustomParser7m_flags',
    ))

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QQmlCustomParser::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QQmlCustomParser::flags() const
    return QQmlCustomParser.Flags(self.uglySide.call(
        'ritual_ZNK16QQmlCustomParser5flagsEv',
    ))

  def errors(self) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlCustomParser::errors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#errors

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlCustomParser::errors() const
    address = self.uglySide.call('ritual_ZNK16QQmlCustomParser6errorsEv')
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  @overload(str)
  def evaluateEnum(self, script: str) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QQmlCustomParser::evaluateEnum(const QString &a0, bool
    *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#evaluateEnum

    Parameters
    ----------

    script : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QQmlCustomParser::evaluateEnum(const QString &a0, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK16QQmlCustomParser12evaluateEnumERK7QStringPb',
        script, ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(str)
  def resolveType(self, name: str) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlCustomParser::resolveType(const
    QString &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#resolveType

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlCustomParser::resolveType(const QString &a0)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlCustomParser11resolveTypeERK7QString', name,
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def typeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Calls Qt's 'QQmlTypeLoader *QQmlCustomParser::typeLoader() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#typeLoader

    Returns
    -------

    Optional[QQmlTypeLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTypeLoader *QQmlCustomParser::typeLoader() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlCustomParser10typeLoaderEv',
    )
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exceptions.SET
  def _setExceptions(self, value: QList[QQmlError]) -> None:
    """
    Writes Qt's data member 'QList<QQmlError> QQmlCustomParser::exceptions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlError
    if isinstance(value, (list, tuple)):
      value = QList[QQmlError](value)
    if not isinstance(value, QList[QQmlError]):
      raise TypeException('exceptions', value, QList[QQmlError])
    #  writes the data member QList<QQmlError> QQmlCustomParser::exceptions
    self.uglySide.call(
        'ritual_set_16QQmlCustomParser10exceptions', self._valueOf(value),
    )

  @engine.SET
  def _setEngine(self, value: QQmlEnginePrivate) -> None:
    """
    Writes Qt's data member 'QQmlEnginePrivate * QQmlCustomParser::engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlEnginePrivate
    if not isinstance(value, (QQmlEnginePrivate, NoneType)):
      raise TypeException('engine', value, QQmlEnginePrivate, NoneType)
    #  writes the data member QQmlEnginePrivate * QQmlCustomParser::engine
    self.uglySide.call(
        'ritual_set_16QQmlCustomParser6engine', self._addressOf(value),
    )

  @validator.SET
  def _setValidator(self, value: QQmlPropertyValidator) -> None:
    """
    Writes Qt's data member 'const QQmlPropertyValidator *
    QQmlCustomParser::validator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlPropertyValidator
    if not isinstance(value, (QQmlPropertyValidator, NoneType)):
      raise TypeException(
          'validator', value, QQmlPropertyValidator, NoneType)
    #  writes the data member const QQmlPropertyValidator *
    #      QQmlCustomParser::validator
    self.uglySide.call(
        'ritual_set_16QQmlCustomParser9validator', self._addressOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QQmlCustomParser::Flags
    QQmlCustomParser::m_flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlCustomParser.Flags):
      raise TypeException('m_flags', value, QQmlCustomParser.Flags)
    #  writes the data member Flags QQmlCustomParser::m_flags
    self.uglySide.call('ritual_set_16QQmlCustomParser7m_flags', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlCustomParser::QQmlCustomParser()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparser.html#QQmlCustomParser
    """
    #  QQmlCustomParser::QQmlCustomParser()
    self._noteCreation(QQmlCustomParser, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlCustomParserC1Ev'))

  @overload(Flags)
  def __init__(self, f: Flags) -> None:
    """
    Notes what was given, for Qt's 'QQmlCustomParser::QQmlCustomParser(Flags
    f)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcustomparser.html#QQmlCustomParser

    Parameters
    ----------

    f : Flags
      Passed on as its number.
    """
    #  QQmlCustomParser::QQmlCustomParser(Flags f)
    self._noteCreation(QQmlCustomParser, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlCustomParserC1E6QFlagsINS_4FlagEE',
        f.value))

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

  def clearErrors(self) -> None:
    """
    Calls Qt's 'void QQmlCustomParser::clearErrors()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#clearErrors
    """
    #  void QQmlCustomParser::clearErrors()
    self.uglySide.call('ritual_ZN16QQmlCustomParser11clearErrorsEv')

  @overload(WAIT['QV4.CompiledData.Binding'], str)
  @overload(NoneType, str)
  def error(
      self,
      binding: Optional[QV4.CompiledData.Binding],
      description: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlCustomParser::error(const QV4::CompiledData::Binding
    *binding, const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#error

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlCustomParser::error(const QV4::CompiledData::Binding
    #      *binding, const QString &description)
    self.uglySide.call(
        'ritual_ZN16QQmlCustomParser5errorEPKN3QV412CompiledData7BindingERK'
        '7QString',
        self._addressOf(binding), description,
    )

  @overload(WAIT['QV4.CompiledData.Object'], str)
  def error(
      self,
      object: Optional[QV4.CompiledData.Object],
      description: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlCustomParser::error(const QV4::CompiledData::Object
    *object, const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#error

    Parameters
    ----------

    object : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlCustomParser::error(const QV4::CompiledData::Object *object,
    #      const QString &description)
    self.uglySide.call(
        'ritual_ZN16QQmlCustomParser5errorEPKN3QV412CompiledData6ObjectERK7'
        'QString',
        self._addressOf(object), description,
    )

  @overload(WAIT['QV4.CompiledData.Location'], str)
  def error(
      self,
      location: QV4.CompiledData.Location,
      description: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlCustomParser::error(const
    QV4::CompiledData::Location &location, const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcustomparser.html#error

    Parameters
    ----------

    location : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlCustomParser::error(const QV4::CompiledData::Location
    #      &location, const QString &description)
    self.uglySide.call(
        'ritual_ZN16QQmlCustomParser5errorERKN3QV412CompiledData8LocationER'
        'K7QString',
        self._valueOf(location), description,
    )

  @staticmethod
  def applyBindings(*__, **_) -> Never:
    """
    Qt's 'void QQmlCustomParser::applyBindings(QObject *a0, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const QList<const
    QV4::CompiledData::Binding *> &a2)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlCustomParser.applyBindings' has no cute function yet. Qt's "
        "'void QQmlCustomParser::applyBindings(QObject *a0, const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const "
        "QList<const QV4::CompiledData::Binding *> &a2)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def verifyBindings(*__, **_) -> Never:
    """
    Qt's 'void QQmlCustomParser::verifyBindings(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0, const QList<const
    QV4::CompiledData::Binding *> &a1)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlCustomParser.verifyBindings' has no cute function yet. Qt's "
        "'void QQmlCustomParser::verifyBindings(const "
        "QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0, const "
        "QList<const QV4::CompiledData::Binding *> &a1)': names "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no "
        "cute class yet.")


#  Qt's 'QHash<int, QQmlCustomParser *>': the QHash from a number to
#  QQmlCustomParser, which 'QHash[int, QQmlCustomParser]' gives. It is
#  completed here, in the file of the class of its values.
QHash.createKind(
    int, QQmlCustomParser, 'address',
    make='ritual_map_make_QHash_int_QQmlCustomParser_ptr',
    put='ritual_map_put_QHash_int_QQmlCustomParser_ptr',
    size='ritual_map_size_QHash_int_QQmlCustomParser_ptr',
    key='ritual_map_key_QHash_int_QQmlCustomParser_ptr',
    value='ritual_map_value_QHash_int_QQmlCustomParser_ptr',
    has='ritual_map_has_QHash_int_QQmlCustomParser_ptr',
    get='ritual_map_get_QHash_int_QQmlCustomParser_ptr',
    drop='ritual_map_drop_QHash_int_QQmlCustomParser_ptr',
)
