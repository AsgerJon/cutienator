"""
QQmlPropertyValidator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertyvalidator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlPropertyValidator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlPropertyCache, QQmlPropertyResolver, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType, QUrl
  from . import QQmlError, QQmlPropertyData, QQmlTypeLoader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QQmlError = WAIT['QQmlError']
  QQmlPropertyData = WAIT['QQmlPropertyData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyValidator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyValidator: a plain Python object standing
  in front of one C++ QQmlPropertyValidator.

  C++ hands a QQmlPropertyValidator around as a copy, so every C++
  QQmlPropertyValidator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyValidator that has a ritual and that
  Python can call so far, 12 names in all: 'tr', 'validate',
  'rootPropertyCache', 'documentSourceUrl', 'typeLoader', 'validateObject',
  'validateLiteralBinding', 'validateObjectBinding', 'canCoerce',
  'recordError', 'stringAt', 'resolvedType'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQmlPropertyValidator that
  Python can read are attributes, 5 in all: 'm_typeLoader', 'imports',
  'qmlUnit', 'propertyCaches', 'bindingPropertyDataPerObject'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyValidator::QQmlPropertyValidator(QQmlTypeLoader
    *typeLoader, const QQmlImports *imports, const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit)':
    names 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no
    cute class yet.
  - Qt's 'QQmlPropertyValidator::~QQmlPropertyValidator()': the destructor:
    Python removes its C++ QQmlPropertyValidator by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlPropertyValidator is created at the first use, not by
    'QQmlPropertyValidator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyValidator back gives a copy the ritual
    made for Python, in a new cute QQmlPropertyValidator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QQmlPropertyValidator::tr(const char *sourceText,
    const char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPropertyValidator::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlPropertyValidator2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyValidator'

  #  Qt's '~QQmlPropertyValidator()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlPropertyValidator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlPropertyValidatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyValidator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_typeLoader = Field()
  imports = Field()
  qmlUnit = Field()
  propertyCaches = Field()
  bindingPropertyDataPerObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_typeLoader.GET
  def _getM_typeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Reads Qt's data member 'QQmlTypeLoader *
    QQmlPropertyValidator::m_typeLoader'.
    """
    #  reads the data member QQmlTypeLoader *
    #      QQmlPropertyValidator::m_typeLoader
    address = self.uglySide.call(
        'ritual_get_21QQmlPropertyValidator12m_typeLoader',
    )
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  @imports.GET
  def _getImports(self) -> Optional[QQmlImports]:
    """
    Reads Qt's data member 'const QQmlImports *
    QQmlPropertyValidator::imports'.
    """
    #  reads the data member const QQmlImports *
    #      QQmlPropertyValidator::imports
    address = self.uglySide.call(
        'ritual_get_21QQmlPropertyValidator7imports',
    )
    from . import QQmlImports
    return QQmlImports._cuteAt(address)

  @qmlUnit.GET
  def _getQmlUnit(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Unit *
    QQmlPropertyValidator::qmlUnit'.
    """
    #  reads the data member const QV4::CompiledData::Unit *
    #      QQmlPropertyValidator::qmlUnit
    address = self.uglySide.call(
        'ritual_get_21QQmlPropertyValidator7qmlUnit',
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector &
    QQmlPropertyValidator::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector &
    #      QQmlPropertyValidator::propertyCaches
    address = self.uglySide.call(
        'ritual_get_21QQmlPropertyValidator14propertyCaches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  @bindingPropertyDataPerObject.GET
  def _getBindingPropertyDataPerObject(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QV4::CompiledData::BindingPropertyData> *
    QQmlPropertyValidator::bindingPropertyDataPerObject'.
    """
    #  reads the data member QList<QV4::CompiledData::BindingPropertyData>
    #      *const QQmlPropertyValidator::bindingPropertyDataPerObject
    return self.uglySide.call(
        'ritual_get_21QQmlPropertyValidator28bindingPropertyDataPerObject',
    )

  def rootPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QQmlPropertyValidator::rootPropertyCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#rootPropertyCache

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr QQmlPropertyValidator::rootPropertyCache()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator17rootPropertyCacheEv',
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  def documentSourceUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlPropertyValidator::documentSourceUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#documentSourceUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlPropertyValidator::documentSourceUrl() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator17documentSourceUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def typeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Calls Qt's 'QQmlTypeLoader *QQmlPropertyValidator::typeLoader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#typeLoader

    Returns
    -------

    Optional[QQmlTypeLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTypeLoader *QQmlPropertyValidator::typeLoader() const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator10typeLoaderEv',
    )
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  @overload(int, WAIT['QV4.CompiledData.Binding'])
  @overload(int, NoneType)
  @overload(int, WAIT['QV4.CompiledData.Binding'], bool)
  @overload(int, NoneType, bool)
  @overload(
      int, WAIT['QV4.CompiledData.Binding'], bool,
      QQmlPropertyResolver.RevisionCheck,
  )
  @overload(int, NoneType, bool, QQmlPropertyResolver.RevisionCheck)
  def validateObject(
      self,
      objectIndex: int,
      instantiatingBinding: Optional[QV4.CompiledData.Binding],
      populatingValueTypeGroupProperty: bool = False,
      checkRevision: QQmlPropertyResolver.RevisionCheck = (
          QQmlPropertyResolver.RevisionCheck.CheckRevision),
  ) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlPropertyValidator::validateObject(int
    objectIndex, const QV4::CompiledData::Binding *instantiatingBinding, bool
    populatingValueTypeGroupProperty, QQmlPropertyResolver::RevisionCheck
    checkRevision) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#validateObject

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.

    instantiatingBinding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    populatingValueTypeGroupProperty : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    checkRevision : QQmlPropertyResolver.RevisionCheck
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlPropertyResolver.RevisionCheck.CheckRevision.

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlPropertyValidator::validateObject(int
    #      objectIndex, const QV4::CompiledData::Binding
    #      *instantiatingBinding, bool populatingValueTypeGroupProperty,
    #      QQmlPropertyResolver::RevisionCheck checkRevision) const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator14validateObjectEiPKN3QV412Compil'
        'edData7BindingEbN20QQmlPropertyResolver13RevisionCheckE',
        objectIndex, self._addressOf(instantiatingBinding),
        populatingValueTypeGroupProperty, checkRevision.value,
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  @overload(
      QQmlPropertyCache.ConstPtr, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QQmlPropertyCache.ConstPtr, QQmlPropertyData, NoneType)
  @overload(
      QQmlPropertyCache.ConstPtr, NoneType, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QQmlPropertyCache.ConstPtr, NoneType, NoneType)
  def validateLiteralBinding(
      self,
      propertyCache: QQmlPropertyCache.ConstPtr,
      property: Optional[QQmlPropertyData],
      binding: Optional[QV4.CompiledData.Binding],
  ) -> QQmlError:
    """
    Calls Qt's 'QQmlError QQmlPropertyValidator::validateLiteralBinding(const
    QQmlPropertyCache::ConstPtr &propertyCache, const QQmlPropertyData
    *property, const QV4::CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#validateLiteralBinding

    Parameters
    ----------

    propertyCache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlError
      A new cute QQmlError around the copy Qt gave back. Python owns it.
    """
    #  QQmlError QQmlPropertyValidator::validateLiteralBinding(const
    #      QQmlPropertyCache::ConstPtr &propertyCache, const QQmlPropertyData
    #      *property, const QV4::CompiledData::Binding *binding) const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator22validateLiteralBindingERKN17QQm'
        'lPropertyCache8ConstPtrEPK16QQmlPropertyDataPKN3QV412CompiledData7'
        'BindingE',
        self._valueOf(propertyCache), self._addressOf(property),
        self._addressOf(binding),
    )
    from . import QQmlError
    return QQmlError._cuteOwning(address)

  @overload(QQmlPropertyData, str, WAIT['QV4.CompiledData.Binding'])
  @overload(QQmlPropertyData, str, NoneType)
  @overload(NoneType, str, WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType, str, NoneType)
  def validateObjectBinding(
      self,
      property: Optional[QQmlPropertyData],
      propertyName: str,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> QQmlError:
    """
    Calls Qt's 'QQmlError QQmlPropertyValidator::validateObjectBinding(const
    QQmlPropertyData *property, const QString &propertyName, const
    QV4::CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#validateObjectBinding

    Parameters
    ----------

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlError
      A new cute QQmlError around the copy Qt gave back. Python owns it.
    """
    #  QQmlError QQmlPropertyValidator::validateObjectBinding(const
    #      QQmlPropertyData *property, const QString &propertyName, const
    #      QV4::CompiledData::Binding *binding) const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator21validateObjectBindingEPK16QQmlP'
        'ropertyDataRK7QStringPKN3QV412CompiledData7BindingE',
        self._addressOf(property), propertyName, self._addressOf(binding),
    )
    from . import QQmlError
    return QQmlError._cuteOwning(address)

  @overload(QMetaType, QQmlPropertyCache.ConstPtr)
  def canCoerce(
      self,
      to: QMetaType,
      fromMo: QQmlPropertyCache.ConstPtr,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyValidator::canCoerce(QMetaType to,
    QQmlPropertyCache::ConstPtr fromMo) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#canCoerce

    Parameters
    ----------

    to : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    fromMo : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.
    """
    #  bool QQmlPropertyValidator::canCoerce(QMetaType to,
    #      QQmlPropertyCache::ConstPtr fromMo) const
    return self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator9canCoerceE9QMetaTypeN17QQmlPrope'
        'rtyCache8ConstPtrE',
        self._valueOf(to), self._valueOf(fromMo),
    )

  @overload(WAIT['QV4.CompiledData.Location'], str)
  def recordError(
      self,
      location: QV4.CompiledData.Location,
      description: str,
  ) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlPropertyValidator::recordError(const
    QV4::CompiledData::Location &location, const QString &description)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#recordError

    Parameters
    ----------

    location : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.

    description : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlPropertyValidator::recordError(const
    #      QV4::CompiledData::Location &location, const QString &description)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator11recordErrorERKN3QV412CompiledDa'
        'ta8LocationERK7QString',
        self._valueOf(location), description,
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  @overload(QQmlError)
  def recordError(self, error: QQmlError) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlPropertyValidator::recordError(const
    QQmlError &error) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#recordError

    Parameters
    ----------

    error : QQmlError
      Passed on as a value: Qt reads the C++ QQmlError, which stays Python's
      own.

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlPropertyValidator::recordError(const QQmlError
    #      &error) const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator11recordErrorERK9QQmlError',
        self._valueOf(error),
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QQmlPropertyValidator::stringAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPropertyValidator::stringAt(int index) const
    return self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator8stringAtEi', index,
    )

  @overload(int)
  def resolvedType(self, id: int) -> Optional[QV4.ResolvedTypeReference]:
    """
    Calls Qt's 'QV4::ResolvedTypeReference
    *QQmlPropertyValidator::resolvedType(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#resolvedType

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.ResolvedTypeReference]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ResolvedTypeReference *QQmlPropertyValidator::resolvedType(int
    #      id) const
    address = self.uglySide.call(
        'ritual_ZNK21QQmlPropertyValidator12resolvedTypeEi', id,
    )
    return QV4.ResolvedTypeReference._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_typeLoader.SET
  def _setM_typeLoader(self, value: QQmlTypeLoader) -> None:
    """
    Writes Qt's data member 'QQmlTypeLoader *
    QQmlPropertyValidator::m_typeLoader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlTypeLoader
    if not isinstance(value, (QQmlTypeLoader, NoneType)):
      raise TypeException('m_typeLoader', value, QQmlTypeLoader, NoneType)
    #  writes the data member QQmlTypeLoader *
    #      QQmlPropertyValidator::m_typeLoader
    self.uglySide.call(
        'ritual_set_21QQmlPropertyValidator12m_typeLoader',
        self._addressOf(value),
    )

  @imports.SET
  def _setImports(self, value: QQmlImports) -> None:
    """
    Writes Qt's data member 'const QQmlImports *
    QQmlPropertyValidator::imports'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlImports
    if not isinstance(value, (QQmlImports, NoneType)):
      raise TypeException('imports', value, QQmlImports, NoneType)
    #  writes the data member const QQmlImports *
    #      QQmlPropertyValidator::imports
    self.uglySide.call(
        'ritual_set_21QQmlPropertyValidator7imports', self._addressOf(value),
    )

  @qmlUnit.SET
  def _setQmlUnit(self, value: QV4.CompiledData.Unit) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Unit *
    QQmlPropertyValidator::qmlUnit'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Unit, NoneType)):
      raise TypeException('qmlUnit', value, QV4.CompiledData.Unit, NoneType)
    #  writes the data member const QV4::CompiledData::Unit *
    #      QQmlPropertyValidator::qmlUnit
    self.uglySide.call(
        'ritual_set_21QQmlPropertyValidator7qmlUnit', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyValidator:
    """
    Gives a new QQmlPropertyValidator made by Qt's copy constructor: a C++
    QQmlPropertyValidator of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlPropertyValidator(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyValidator:
    """As '__copy__': C++ copies a QQmlPropertyValidator whole."""
    return QQmlPropertyValidator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQmlPropertyValidator) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyValidator::QQmlPropertyValidator(const QQmlPropertyValidator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#QQmlPropertyValidator

    Parameters
    ----------

    other : QQmlPropertyValidator
      Passed on as a value: Qt reads the C++ QQmlPropertyValidator, which
      stays Python's own.
    """
    #  QQmlPropertyValidator::QQmlPropertyValidator(const
    #      QQmlPropertyValidator &other)
    self._noteCreation(QQmlPropertyValidator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlPropertyValidatorC1ERKS_',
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

  def validate(self) -> QList[QQmlError]:
    """
    Calls Qt's 'QList<QQmlError> QQmlPropertyValidator::validate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertyvalidator.html#validate

    Returns
    -------

    QList[QQmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlError> QQmlPropertyValidator::validate()
    address = self.uglySide.call(
        'ritual_ZN21QQmlPropertyValidator8validateEv',
    )
    from . import QQmlError
    return QList[QQmlError]._cuteOwning(address)
