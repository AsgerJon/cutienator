"""
QQmlImportInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlImportInstance to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlDirParser

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QTypeRevision
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTypeRevision = WAIT['QTypeRevision']


class QQmlImportInstance(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlImportInstance: a plain Python object standing in
  front of one C++ QQmlImportInstance.

  C++ hands a QQmlImportInstance around as a copy, so every C++
  QQmlImportInstance behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlImportInstance that has a ritual and that Python
  can call so far, 1 name in all: 'getVersionedScripts'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlImportInstance that Python can read are attributes, 8 in all: 'uri',
  'url', 'version', 'isLibrary', 'implicitlyImported', 'isInlineComponent',
  'precedence', 'qmlDirScripts'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlImportInstance::~QQmlImportInstance()': the destructor: Python
    removes its C++ QQmlImportInstance by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQmlImportInstance is created at the first use, not by
    'QQmlImportInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlImportInstance back gives a copy the ritual made
    for Python, in a new cute QQmlImportInstance.
  - Each name of Qt's QQmlImportInstance that has no cute function yet,
    'resolveType', 'setQmldirContent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlImportInstance, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Precedence(CuteNum):
    """
    The enum 'QQmlImportInstance::Precedence' of Qt, with the 3 names Qt
    gives in it.
    """

    Lowest = Kee[int](255)
    Implicit = Kee[int](127)
    Highest = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QList[QQmlDirParser.Script], QTypeRevision)
  def getVersionedScripts(
      qmldirscripts: QList[QQmlDirParser.Script],
      version: QTypeRevision,
  ) -> QList[QQmlDirParser.Script]:
    """
    Calls Qt's 'QQmlDirScripts QQmlImportInstance::getVersionedScripts(const
    QQmlDirScripts &qmldirscripts, QTypeRevision version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimportinstance.html#getVersionedScripts

    Parameters
    ----------

    qmldirscripts : QList[QQmlDirParser.Script]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    Returns
    -------

    QList[QQmlDirParser.Script]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QQmlDirScripts QQmlImportInstance::getVersionedScripts(const
    #      QQmlDirScripts &qmldirscripts, QTypeRevision version)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN18QQmlImportInstance19getVersionedScriptsERK5QListIN13QQm'
        'lDirParser6ScriptEE13QTypeRevision',
        CuteMixin._valueOf(qmldirscripts), CuteMixin._valueOf(version),
    )
    return QList[QQmlDirParser.Script]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlImportInstance'

  #  Qt's '~QQmlImportInstance()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlImportInstance behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlImportInstanceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlImportInstance, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  uri = Field()
  url = Field()
  version = Field()
  isLibrary = Field()
  implicitlyImported = Field()
  isInlineComponent = Field()
  precedence = Field()
  qmlDirScripts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uri.GET
  def _getUri(self) -> str:
    """
    Reads Qt's data member 'QString QQmlImportInstance::uri'.
    """
    #  reads the data member QString QQmlImportInstance::uri
    return self.uglySide.call('ritual_get_18QQmlImportInstance3uri')

  @url.GET
  def _getUrl(self) -> str:
    """
    Reads Qt's data member 'QString QQmlImportInstance::url'.
    """
    #  reads the data member QString QQmlImportInstance::url
    return self.uglySide.call('ritual_get_18QQmlImportInstance3url')

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlImportInstance::version' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlImportInstance. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTypeRevision QQmlImportInstance::version
    address = self.uglySide.call('ritual_get_18QQmlImportInstance7version')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @isLibrary.GET
  def _getIsLibrary(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlImportInstance::isLibrary'.
    """
    #  reads the data member bool QQmlImportInstance::isLibrary
    return self.uglySide.call('ritual_get_18QQmlImportInstance9isLibrary')

  @implicitlyImported.GET
  def _getImplicitlyImported(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlImportInstance::implicitlyImported'.
    """
    #  reads the data member bool QQmlImportInstance::implicitlyImported
    return self.uglySide.call(
        'ritual_get_18QQmlImportInstance18implicitlyImported',
    )

  @isInlineComponent.GET
  def _getIsInlineComponent(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlImportInstance::isInlineComponent'.
    """
    #  reads the data member bool QQmlImportInstance::isInlineComponent
    return self.uglySide.call(
        'ritual_get_18QQmlImportInstance17isInlineComponent',
    )

  @precedence.GET
  def _getPrecedence(self) -> int:
    """
    Reads Qt's data member 'quint8 QQmlImportInstance::precedence'.
    """
    #  reads the data member quint8 QQmlImportInstance::precedence
    return self.uglySide.call('ritual_get_18QQmlImportInstance10precedence')

  @qmlDirScripts.GET
  def _getQmlDirScripts(self) -> QList[QQmlDirParser.Script]:
    """
    Reads Qt's data member 'QQmlDirScripts QQmlImportInstance::qmlDirScripts'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlImportInstance. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlDirScripts QQmlImportInstance::qmlDirScripts
    address = self.uglySide.call(
        'ritual_get_18QQmlImportInstance13qmlDirScripts',
    )
    return QList[QQmlDirParser.Script]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlImportInstance::uri'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member QString QQmlImportInstance::uri
    self.uglySide.call('ritual_set_18QQmlImportInstance3uri', value)

  @url.SET
  def _setUrl(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlImportInstance::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('url', value, str)
    #  writes the data member QString QQmlImportInstance::url
    self.uglySide.call('ritual_set_18QQmlImportInstance3url', value)

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlImportInstance::version'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlImportInstance::version
    self.uglySide.call(
        'ritual_set_18QQmlImportInstance7version', self._valueOf(value),
    )

  @isLibrary.SET
  def _setIsLibrary(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlImportInstance::isLibrary'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isLibrary', value, bool)
    #  writes the data member bool QQmlImportInstance::isLibrary
    self.uglySide.call('ritual_set_18QQmlImportInstance9isLibrary', value)

  @implicitlyImported.SET
  def _setImplicitlyImported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlImportInstance::implicitlyImported'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('implicitlyImported', value, bool)
    #  writes the data member bool QQmlImportInstance::implicitlyImported
    self.uglySide.call(
        'ritual_set_18QQmlImportInstance18implicitlyImported', value,
    )

  @isInlineComponent.SET
  def _setIsInlineComponent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlImportInstance::isInlineComponent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInlineComponent', value, bool)
    #  writes the data member bool QQmlImportInstance::isInlineComponent
    self.uglySide.call(
        'ritual_set_18QQmlImportInstance17isInlineComponent', value,
    )

  @precedence.SET
  def _setPrecedence(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QQmlImportInstance::precedence'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('precedence', value, int)
    #  writes the data member quint8 QQmlImportInstance::precedence
    self.uglySide.call('ritual_set_18QQmlImportInstance10precedence', value)

  @qmlDirScripts.SET
  def _setQmlDirScripts(self, value: QList[QQmlDirParser.Script]) -> None:
    """
    Writes Qt's data member 'QQmlDirScripts
    QQmlImportInstance::qmlDirScripts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlDirParser.Script](value)
    if not isinstance(value, QList[QQmlDirParser.Script]):
      raise TypeException(
          'qmlDirScripts', value, QList[QQmlDirParser.Script])
    #  writes the data member QQmlDirScripts
    #      QQmlImportInstance::qmlDirScripts
    self.uglySide.call(
        'ritual_set_18QQmlImportInstance13qmlDirScripts',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlImportInstance:
    """
    Gives a new QQmlImportInstance made by Qt's copy constructor: a C++
    QQmlImportInstance of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlImportInstance(self)

  def __deepcopy__(self, memo: dict) -> QQmlImportInstance:
    """As '__copy__': C++ copies a QQmlImportInstance whole."""
    return QQmlImportInstance(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlImportInstance::QQmlImportInstance()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimportinstance.html#QQmlImportInstance
    """
    #  QQmlImportInstance::QQmlImportInstance()
    self._noteCreation(QQmlImportInstance, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlImportInstanceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlImportInstance) -> None:
    """
    Notes what was given, for Qt's
    'QQmlImportInstance::QQmlImportInstance(const QQmlImportInstance
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimportinstance.html#QQmlImportInstance

    Parameters
    ----------

    other : QQmlImportInstance
      Passed on as a value: Qt reads the C++ QQmlImportInstance, which stays
      Python's own.
    """
    #  QQmlImportInstance::QQmlImportInstance(const QQmlImportInstance
    #      &other)
    self._noteCreation(QQmlImportInstance, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlImportInstanceC1ERKS_',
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
  def resolveType(*__, **_) -> Never:
    """
    Qt's 'bool QQmlImportInstance::resolveType(QQmlTypeLoader *typeLoader,
    const QHashedStringRef &type, QTypeRevision *version_return, QQmlType
    *type_return, const QString *base, bool *typeRecursionDetected,
    QQmlType::RegistrationType a6, QQmlImport::RecursionRestriction
    recursionRestriction, QList<QQmlError> *errors) const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'dotqml_string'.
    """
    raise NotImplementedError(
        "'QQmlImportInstance.resolveType' has no cute function yet. Qt's "
        "'bool QQmlImportInstance::resolveType(QQmlTypeLoader *typeLoader, "
        "const QHashedStringRef &type, QTypeRevision *version_return, "
        "QQmlType *type_return, const QString *base, bool "
        "*typeRecursionDetected, QQmlType::RegistrationType a6, "
        "QQmlImport::RecursionRestriction recursionRestriction, "
        "QList<QQmlError> *errors) const': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'dotqml_string'.")

  @staticmethod
  def setQmldirContent(*__, **_) -> Never:
    """
    Qt's 'bool QQmlImportInstance::setQmldirContent(const QString
    &resolvedUrl, const QQmlTypeLoaderQmldirContent &qmldir,
    QQmlImportNamespace *nameSpace, QList<QQmlError> *errors)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'Slash'.
    """
    raise NotImplementedError(
        "'QQmlImportInstance.setQmldirContent' has no cute function yet. "
        "Qt's 'bool QQmlImportInstance::setQmldirContent(const QString "
        "&resolvedUrl, const QQmlTypeLoaderQmldirContent &qmldir, "
        "QQmlImportNamespace *nameSpace, QList<QQmlError> *errors)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier 'Slash'.")


#  Qt's 'QList<QQmlImportInstance *>': the list of QQmlImportInstance, which
#  'QList[QQmlImportInstance]' gives. It is made here, so that there is one
#  as soon as there can be a QQmlImportInstance.
QList.createSpecialization(
    QQmlImportInstance, 'address',
    make='ritual_list_make_QQmlImportInstance_ptr',
    add='ritual_list_add_QQmlImportInstance_ptr',
    size='ritual_list_size_QQmlImportInstance_ptr',
    at='ritual_list_at_QQmlImportInstance_ptr',
    drop='ritual_list_drop_QQmlImportInstance_ptr',
)
