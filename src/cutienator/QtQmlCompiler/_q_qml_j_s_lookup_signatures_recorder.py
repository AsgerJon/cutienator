"""
QQmlJSLookupSignaturesRecorder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljslookupsignatures_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSLookupSignaturesRecorder to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSTypeResolver
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSTypeResolver = WAIT['QQmlJSTypeResolver']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSLookupSignaturesRecorder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSLookupSignaturesRecorder: a plain Python object
  standing in front of one C++ QQmlJSLookupSignaturesRecorder.

  C++ hands a QQmlJSLookupSignaturesRecorder around as a copy, so every C++
  QQmlJSLookupSignaturesRecorder behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlJSLookupSignaturesRecorder that has a ritual and
  that Python can call so far, 1 name in all: 'rejectMessage'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJSLookupSignaturesRecorder that Python can read are attributes, 3 in
  all: 'm_currentFilePath', 'm_typeResolver', 'm_rejectMessage'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::AOTLookupValidation::LookupSignatures
    QQmlJSLookupSignaturesRecorder::signatures() const': gives a type Python
    has no way to take yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::recordPropertyLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaProperty &prop)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::recordMethodLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaMethod &method)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::recordEnumKeyLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaEnum &metaEnum, const
    QString &keyName)': names 'QQmlJSScope::ConstPtr', which has no cute
    class yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::cantDesync(const
    QQmlJSScope::ConstPtr &base) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::safeBase(const
    QQmlJSScope::ConstPtr &base) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
  - Qt's 'bool QQmlJSLookupSignaturesRecorder::isUnnamedCompositeType(const
    QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
  - Qt's 'std::optional<QQmlPrivate::AOTLookupValidation::Type>
    QQmlJSLookupSignaturesRecorder::type(const QQmlJSScope::ConstPtr &type)':
    names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'QQmlJSLookupSignaturesRecorder::~QQmlJSLookupSignaturesRecorder()':
    the destructor: Python removes its C++ QQmlJSLookupSignaturesRecorder by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSLookupSignaturesRecorder is created at the first use, not
    by 'QQmlJSLookupSignaturesRecorder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSLookupSignaturesRecorder back gives a copy the
    ritual made for Python, in a new cute QQmlJSLookupSignaturesRecorder.
  - Each name of Qt's QQmlJSLookupSignaturesRecorder that has no cute
    function yet, 'cantDesync', 'isUnnamedCompositeType',
    'recordEnumKeyLookup', 'recordMethodLookup', 'recordPropertyLookup',
    'safeBase', 'signatures', 'type', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSLookupSignaturesRecorder'

  #  Qt's '~QQmlJSLookupSignaturesRecorder()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlJSLookupSignaturesRecorder behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQmlJSLookupSignaturesRecorderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSLookupSignaturesRecorder, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_currentFilePath = Field()
  m_typeResolver = Field()
  m_rejectMessage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentFilePath.GET
  def _getM_currentFilePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSLookupSignaturesRecorder::m_currentFilePath'.
    """
    #  reads the data member const QString
    #      QQmlJSLookupSignaturesRecorder::m_currentFilePath
    return self.uglySide.call(
        'ritual_get_30QQmlJSLookupSignaturesRecorder17m_currentFilePath',
    )

  @m_typeResolver.GET
  def _getM_typeResolver(self) -> Optional[QQmlJSTypeResolver]:
    """
    Reads Qt's data member 'const QQmlJSTypeResolver *
    QQmlJSLookupSignaturesRecorder::m_typeResolver'.
    """
    #  reads the data member const QQmlJSTypeResolver *
    #      QQmlJSLookupSignaturesRecorder::m_typeResolver
    address = self.uglySide.call(
        'ritual_get_30QQmlJSLookupSignaturesRecorder14m_typeResolver',
    )
    from . import QQmlJSTypeResolver
    return QQmlJSTypeResolver._cuteAt(address)

  @m_rejectMessage.GET
  def _getM_rejectMessage(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSLookupSignaturesRecorder::m_rejectMessage'.
    """
    #  reads the data member QString
    #      QQmlJSLookupSignaturesRecorder::m_rejectMessage
    return self.uglySide.call(
        'ritual_get_30QQmlJSLookupSignaturesRecorder15m_rejectMessage',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_typeResolver.SET
  def _setM_typeResolver(self, value: QQmlJSTypeResolver) -> None:
    """
    Writes Qt's data member 'const QQmlJSTypeResolver *
    QQmlJSLookupSignaturesRecorder::m_typeResolver'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlJSTypeResolver
    if not isinstance(value, (QQmlJSTypeResolver, NoneType)):
      raise TypeException(
          'm_typeResolver', value, QQmlJSTypeResolver, NoneType)
    #  writes the data member const QQmlJSTypeResolver *
    #      QQmlJSLookupSignaturesRecorder::m_typeResolver
    self.uglySide.call(
        'ritual_set_30QQmlJSLookupSignaturesRecorder14m_typeResolver',
        self._addressOf(value),
    )

  @m_rejectMessage.SET
  def _setM_rejectMessage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSLookupSignaturesRecorder::m_rejectMessage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_rejectMessage', value, str)
    #  writes the data member QString
    #      QQmlJSLookupSignaturesRecorder::m_rejectMessage
    self.uglySide.call(
        'ritual_set_30QQmlJSLookupSignaturesRecorder15m_rejectMessage',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSLookupSignaturesRecorder:
    """
    Gives a new QQmlJSLookupSignaturesRecorder made by Qt's copy constructor:
    a C++ QQmlJSLookupSignaturesRecorder of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlJSLookupSignaturesRecorder(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSLookupSignaturesRecorder:
    """As '__copy__': C++ copies a QQmlJSLookupSignaturesRecorder whole."""
    return QQmlJSLookupSignaturesRecorder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QQmlJSTypeResolver)
  @overload(str, NoneType)
  def __init__(
      self,
      currentFilePath: str,
      typeResolver: Optional[QQmlJSTypeResolver],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSLookupSignaturesRecorder::QQmlJSLookupSignaturesRecorder(const
    QString &currentFilePath, const QQmlJSTypeResolver *typeResolver)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslookupsignaturesrecorder.html

    Parameters
    ----------

    currentFilePath : str
      Passed on as it is: a QString is made of it for the call.

    typeResolver : Optional[QQmlJSTypeResolver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJSLookupSignaturesRecorder::QQmlJSLookupSignaturesRecorder(const
    #      QString &currentFilePath, const QQmlJSTypeResolver *typeResolver)
    self._noteCreation(
        QQmlJSLookupSignaturesRecorder, lambda: Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZN30QQmlJSLookupSignaturesRecorderC1ERK7QStringPK18QQml'
            'JSTypeResolver',
            currentFilePath, self._addressOf(typeResolver),
        ))

  @overload(THIS)
  def __init__(self, other: QQmlJSLookupSignaturesRecorder) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSLookupSignaturesRecorder::QQmlJSLookupSignaturesRecorder(const
    QQmlJSLookupSignaturesRecorder &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslookupsignaturesrecorder.html

    Parameters
    ----------

    other : QQmlJSLookupSignaturesRecorder
      Passed on as a value: Qt reads the C++ QQmlJSLookupSignaturesRecorder,
      which stays Python's own.
    """
    #  QQmlJSLookupSignaturesRecorder::QQmlJSLookupSignaturesRecorder(const
    #      QQmlJSLookupSignaturesRecorder &other)
    self._noteCreation(
        QQmlJSLookupSignaturesRecorder, lambda: Rituals.callFrom(
            'QtQmlCompiler',
            'ritual_ZN30QQmlJSLookupSignaturesRecorderC1ERKS_',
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

  def rejectMessage(self) -> str:
    """
    Calls Qt's 'QString QQmlJSLookupSignaturesRecorder::rejectMessage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljslookupsignaturesrecorder.html#rejectMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSLookupSignaturesRecorder::rejectMessage()
    return self.uglySide.call(
        'ritual_ZN30QQmlJSLookupSignaturesRecorder13rejectMessageEv',
    )

  @staticmethod
  def cantDesync(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::cantDesync(const
    QQmlJSScope::ConstPtr &base) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.cantDesync' has no cute function "
        "yet. Qt's 'bool QQmlJSLookupSignaturesRecorder::cantDesync(const "
        "QQmlJSScope::ConstPtr &base) const': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def isUnnamedCompositeType(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::isUnnamedCompositeType(const
    QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.isUnnamedCompositeType' has no "
        "cute function yet. Qt's 'bool "
        "QQmlJSLookupSignaturesRecorder::isUnnamedCompositeType(const "
        "QQmlJSScope::ConstPtr &type) const': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def recordEnumKeyLookup(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::recordEnumKeyLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaEnum &metaEnum, const
    QString &keyName)': names 'QQmlJSScope::ConstPtr', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.recordEnumKeyLookup' has no cute "
        "function yet. Qt's 'bool "
        "QQmlJSLookupSignaturesRecorder::recordEnumKeyLookup(const "
        "QQmlJSScope::ConstPtr &base, const QQmlJSMetaEnum &metaEnum, const "
        "QString &keyName)': names 'QQmlJSScope::ConstPtr', which has no "
        "cute class yet.")

  @staticmethod
  def recordMethodLookup(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::recordMethodLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaMethod &method)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.recordMethodLookup' has no cute "
        "function yet. Qt's 'bool "
        "QQmlJSLookupSignaturesRecorder::recordMethodLookup(const "
        "QQmlJSScope::ConstPtr &base, const QQmlJSMetaMethod &method)': "
        "names 'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def recordPropertyLookup(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::recordPropertyLookup(const
    QQmlJSScope::ConstPtr &base, const QQmlJSMetaProperty &prop)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.recordPropertyLookup' has no cute "
        "function yet. Qt's 'bool "
        "QQmlJSLookupSignaturesRecorder::recordPropertyLookup(const "
        "QQmlJSScope::ConstPtr &base, const QQmlJSMetaProperty &prop)': "
        "names 'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def safeBase(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSLookupSignaturesRecorder::safeBase(const
    QQmlJSScope::ConstPtr &base) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.safeBase' has no cute function "
        "yet. Qt's 'bool QQmlJSLookupSignaturesRecorder::safeBase(const "
        "QQmlJSScope::ConstPtr &base) const': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def signatures(*__, **_) -> Never:
    """
    Qt's 'QQmlPrivate::AOTLookupValidation::LookupSignatures
    QQmlJSLookupSignaturesRecorder::signatures() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.signatures' has no cute function "
        "yet. Qt's 'QQmlPrivate::AOTLookupValidation::LookupSignatures "
        "QQmlJSLookupSignaturesRecorder::signatures() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def type(*__, **_) -> Never:
    """
    Qt's 'std::optional<QQmlPrivate::AOTLookupValidation::Type>
    QQmlJSLookupSignaturesRecorder::type(const QQmlJSScope::ConstPtr &type)':
    names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSLookupSignaturesRecorder.type' has no cute function yet. "
        "Qt's 'std::optional<QQmlPrivate::AOTLookupValidation::Type> "
        "QQmlJSLookupSignaturesRecorder::type(const QQmlJSScope::ConstPtr "
        "&type)': names 'QQmlJSScope::ConstPtr', which has no cute class "
        "yet.")
