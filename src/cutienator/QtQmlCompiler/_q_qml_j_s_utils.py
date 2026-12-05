"""
QQmlJSUtils binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSUtils to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from ..QtQml import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSFixSuggestion, QQmlJSMetaProperty
  from . import QQmlJSResourceFileMapper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaProperty = WAIT['QQmlJSMetaProperty']
  QQmlJSResourceFileMapper = WAIT['QQmlJSResourceFileMapper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSUtils(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSUtils: a plain Python object standing in front
  of one C++ QQmlJSUtils.

  C++ hands a QQmlJSUtils around as a copy, so every C++ QQmlJSUtils behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSUtils that has a ritual and that Python can
  call so far, 6 names in all: 'constRefify',
  'bindablePropertyHasDefaultAccessor', 'didYouMean',
  'resourceFilesFromBuildFolders', 'qmlSourcePathFromBuildPath',
  'qmlBuildPathFromSourcePath'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'std::optional<QQmlJSMetaProperty>
    QQmlJSUtils::changeHandlerProperty(const QQmlJSScope::ConstPtr &scope,
    QStringView signalName)': names 'QQmlJSScope::ConstPtr', which has no
    cute class yet.
  - Qt's 'std::optional<QQmlJSMetaProperty>
    QQmlJSUtils::propertyFromChangedHandler(const QQmlJSScope::ConstPtr
    &scope, QStringView changedHandler)': names 'QQmlJSScope::ConstPtr',
    which has no cute class yet.
  - Qt's 'bool QQmlJSUtils::hasCompositeBase(const QQmlJSScope::ConstPtr
    &scope)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'ResolvedAlias QQmlJSUtils::resolveAlias(const QQmlJSTypeResolver
    *typeResolver, const QQmlJSMetaProperty &property, const
    QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor &visitor)':
    names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'ResolvedAlias QQmlJSUtils::resolveAlias(const QQmlJSScopesById
    &idScopes, const QQmlJSMetaProperty &property, const
    QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor &visitor)':
    names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'std::variant<QString, QQmlJS::DiagnosticMessage>
    QQmlJSUtils::sourceDirectoryPath(const QQmlJSImporter *importer, const
    QString &buildDirectoryPath)': gives a type Python has no way to take
    yet.
  - Qt's 'QStringList QQmlJSUtils::cleanPaths(QStringList &&paths)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QString QQmlJSUtils::getScopeName(const QQmlJSScope::ConstPtr
    &scope, QQmlJSScope::ScopeType type)': names 'QQmlJSScope::ConstPtr',
    which has no cute class yet.
  - Qt's 'QString QQmlJSUtils::fileSelectorFor(const QQmlJSScope::ConstPtr
    &scope1)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'QQmlJSUtils::~QQmlJSUtils()': the destructor: Python removes its
    C++ QQmlJSUtils by it, and has no other use for it.

  What has no ritual
  ------------------

  6 of the 24 functions Qt declares: 6 a template.

  What to expect
  --------------

  - The C++ QQmlJSUtils is created at the first use, not by
    'QQmlJSUtils(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSUtils back gives a copy the ritual made for
    Python, in a new cute QQmlJSUtils.
  - Each name of Qt's QQmlJSUtils that has no cute function yet,
    'changeHandlerProperty', 'cleanPaths', 'deduplicate', 'escapeString',
    'fileSelectorFor', 'getScopeName', 'hasCompositeBase',
    'propertyFromChangedHandler', 'resolveAlias',
    'searchBaseAndExtensionTypes', 'sourceDirectoryPath', 'toLiteral',
    'traverseFollowingMetaObjectHierarchy',
    'traverseFollowingQmlIrObjectStructure', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSUtils, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class PropertyAccessor(CuteNum):
    """
    The enum 'QQmlJSUtils::PropertyAccessor' of Qt, with the 2 names Qt gives
    in it.
    """

    PropertyAccessor_Read = Kee[int](0)
    PropertyAccessor_Write = Kee[int](1)

  class ResolvedAliasTarget(CuteNum):
    """
    The enum 'QQmlJSUtils::ResolvedAliasTarget' of Qt, with the 3 names Qt
    gives in it.
    """

    AliasTarget_Invalid = Kee[int](0)
    AliasTarget_Property = Kee[int](1)
    AliasTarget_Object = Kee[int](2)

  #  The classes Qt writes inside QQmlJSUtils, each a class in here as in
  #  C++.

  class AliasResolutionVisitor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSUtils::AliasResolutionVisitor: a plain Python
    object standing in front of one C++ QQmlJSUtils::AliasResolutionVisitor.

    C++ hands a QQmlJSUtils::AliasResolutionVisitor around as a copy, so
    every C++ QQmlJSUtils::AliasResolutionVisitor behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSUtils::AliasResolutionVisitor yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSUtils::AliasResolutionVisitor::~AliasResolutionVisitor()':
      the destructor: Python removes its C++
      QQmlJSUtils::AliasResolutionVisitor by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSUtils::AliasResolutionVisitor is created at the first
      use, not by 'QQmlJSUtils::AliasResolutionVisitor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSUtils::AliasResolutionVisitor back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSUtils::AliasResolutionVisitor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSUtils::AliasResolutionVisitor'

    #  Qt's '~QQmlJSUtils::AliasResolutionVisitor()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSUtils::AliasResolutionVisitor
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlJSUtils22AliasResolutionVisitorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AliasResolutionVisitor:
      """
      Gives a new QQmlJSUtils::AliasResolutionVisitor made by Qt's copy
      constructor: a C++ QQmlJSUtils::AliasResolutionVisitor of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSUtils.AliasResolutionVisitor(self)

    def __deepcopy__(self, memo: dict) -> AliasResolutionVisitor:
      """As '__copy__': C++ copies a QQmlJSUtils::AliasResolutionVisitor whole."""
      return QQmlJSUtils.AliasResolutionVisitor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsutils-aliasresolutionvisitor.html
      """
      #  QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor()
      self._noteCreation(
          QQmlJSUtils.AliasResolutionVisitor, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSUtils22AliasResolutionVisitorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSUtils.AliasResolutionVisitor) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor(const
      QQmlJSUtils::AliasResolutionVisitor &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsutils-aliasresolutionvisitor.html

      Parameters
      ----------

      other : QQmlJSUtils.AliasResolutionVisitor
        Passed on as a value: Qt reads the C++
        QQmlJSUtils::AliasResolutionVisitor, which stays Python's own.
      """
      #  QQmlJSUtils::AliasResolutionVisitor::AliasResolutionVisitor(const
      #      QQmlJSUtils::AliasResolutionVisitor &other)
      self._noteCreation(
          QQmlJSUtils.AliasResolutionVisitor, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSUtils22AliasResolutionVisitorC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class ResolvedAlias(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSUtils::ResolvedAlias: a plain Python object
    standing in front of one C++ QQmlJSUtils::ResolvedAlias.

    C++ hands a QQmlJSUtils::ResolvedAlias around as a copy, so every C++
    QQmlJSUtils::ResolvedAlias behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlJSUtils::ResolvedAlias yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSUtils::ResolvedAlias that Python can read are attributes, 1 in all:
    'property'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSUtils::ResolvedAlias::~ResolvedAlias()': the destructor:
      Python removes its C++ QQmlJSUtils::ResolvedAlias by it, and has no
      other use for it.
    - Qt's 'reads the data member ResolvedAliasTarget
      QQmlJSUtils::ResolvedAlias::kind': gives the enum
      'QQmlJSUtils::ResolvedAliasTarget', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QQmlJSUtils::ResolvedAlias is created at the first use, not by
      'QQmlJSUtils::ResolvedAlias(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSUtils::ResolvedAlias back gives a copy the
      ritual made for Python, in a new cute QQmlJSUtils::ResolvedAlias.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSUtils::ResolvedAlias'

    #  Qt's '~QQmlJSUtils::ResolvedAlias()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSUtils::ResolvedAlias behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlJSUtils13ResolvedAliasD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSUtils::ResolvedAlias, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    property = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @property.GET
    def _getProperty(self) -> QQmlJSMetaProperty:
      """
      Reads Qt's data member 'QQmlJSMetaProperty
      QQmlJSUtils::ResolvedAlias::property' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlJSUtils::ResolvedAlias. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJSMetaProperty
      #      QQmlJSUtils::ResolvedAlias::property
      address = self.uglySide.call(
          'ritual_get_11QQmlJSUtils13ResolvedAlias8property',
      )
      from . import QQmlJSMetaProperty
      return QQmlJSMetaProperty._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @property.SET
    def _setProperty(self, value: QQmlJSMetaProperty) -> None:
      """
      Writes Qt's data member 'QQmlJSMetaProperty
      QQmlJSUtils::ResolvedAlias::property'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQmlJSMetaProperty
      if not isinstance(value, QQmlJSMetaProperty):
        raise TypeException('property', value, QQmlJSMetaProperty)
      #  writes the data member QQmlJSMetaProperty
      #      QQmlJSUtils::ResolvedAlias::property
      self.uglySide.call(
          'ritual_set_11QQmlJSUtils13ResolvedAlias8property',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResolvedAlias:
      """
      Gives a new QQmlJSUtils::ResolvedAlias made by Qt's copy constructor: a
      C++ QQmlJSUtils::ResolvedAlias of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlJSUtils.ResolvedAlias(self)

    def __deepcopy__(self, memo: dict) -> ResolvedAlias:
      """As '__copy__': C++ copies a QQmlJSUtils::ResolvedAlias whole."""
      return QQmlJSUtils.ResolvedAlias(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSUtils::ResolvedAlias::ResolvedAlias()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsutils-resolvedalias.html#ResolvedAlias
      """
      #  QQmlJSUtils::ResolvedAlias::ResolvedAlias()
      self._noteCreation(QQmlJSUtils.ResolvedAlias, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN11QQmlJSUtils13ResolvedAliasC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlJSUtils.ResolvedAlias) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSUtils::ResolvedAlias::ResolvedAlias(const
      QQmlJSUtils::ResolvedAlias &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsutils-resolvedalias.html#ResolvedAlias

      Parameters
      ----------

      other : QQmlJSUtils.ResolvedAlias
        Passed on as a value: Qt reads the C++ QQmlJSUtils::ResolvedAlias,
        which stays Python's own.
      """
      #  QQmlJSUtils::ResolvedAlias::ResolvedAlias(const
      #      QQmlJSUtils::ResolvedAlias &other)
      self._noteCreation(QQmlJSUtils.ResolvedAlias, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN11QQmlJSUtils13ResolvedAliasC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def constRefify(type: str) -> str:
    """
    Calls Qt's 'QString QQmlJSUtils::constRefify(QString type)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsutils.html#constRefify

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSUtils::constRefify(QString type)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSUtils11constRefifyE7QString',
        type,
    )

  @staticmethod
  @overload(QQmlJSMetaProperty, PropertyAccessor)
  def bindablePropertyHasDefaultAccessor(
      p: QQmlJSMetaProperty,
      accessor: PropertyAccessor,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlJSUtils::bindablePropertyHasDefaultAccessor(const
    QQmlJSMetaProperty &p, PropertyAccessor accessor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsutils.html

    Parameters
    ----------

    p : QQmlJSMetaProperty
      Passed on as a value: Qt reads the C++ QQmlJSMetaProperty, which stays
      Python's own.

    accessor : PropertyAccessor
      Passed on as its number.
    """
    #  bool QQmlJSUtils::bindablePropertyHasDefaultAccessor(const
    #      QQmlJSMetaProperty &p, PropertyAccessor accessor)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSUtils34bindablePropertyHasDefaultAccessorERK18QQm'
        'lJSMetaPropertyNS_16PropertyAccessorE',
        CuteMixin._valueOf(p), accessor.value,
    )

  @staticmethod
  @overload(str, QStringList, str, WAIT['QQmlJS.SourceLocation'])
  def didYouMean(
      userInput: str,
      candidates: QStringList,
      filename: str,
      location: QQmlJS.SourceLocation,
  ) -> Optional[QQmlJSFixSuggestion]:
    """
    Calls Qt's 'std::optional<QQmlJSFixSuggestion>
    QQmlJSUtils::didYouMean(const QString &userInput, QStringList candidates,
    const QString &filename, const QQmlJS::SourceLocation &location)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsutils.html#didYouMean

    Parameters
    ----------

    userInput : str
      Passed on as it is: a QString is made of it for the call.

    candidates : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    filename : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    Returns
    -------

    Optional[QQmlJSFixSuggestion]
      A new cute QQmlJSFixSuggestion around the copy Qt gave back. Python
      owns it. None where Qt gave back none.
    """
    #  std::optional<QQmlJSFixSuggestion> QQmlJSUtils::didYouMean(const
    #      QString &userInput, QStringList candidates, const QString
    #      &filename, const QQmlJS::SourceLocation &location)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSUtils10didYouMeanERK7QString5QListIS0_ES2_RKN6QQm'
        'lJS14SourceLocationE',
        userInput, CuteMixin._valueOf(candidates), filename,
        CuteMixin._valueOf(location),
    )
    if address is None:
      return None
    from . import QQmlJSFixSuggestion
    return QQmlJSFixSuggestion._cuteOwning(address)

  @staticmethod
  @overload(QStringList)
  def resourceFilesFromBuildFolders(
      buildFolders: QStringList,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSUtils::resourceFilesFromBuildFolders(const
    QStringList &buildFolders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsutils.html#resourceFilesFromBuildFolders

    Parameters
    ----------

    buildFolders : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSUtils::resourceFilesFromBuildFolders(const
    #      QStringList &buildFolders)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSUtils29resourceFilesFromBuildFoldersERK5QListI7QS'
        'tringE',
        CuteMixin._valueOf(buildFolders),
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(QQmlJSResourceFileMapper, str)
  @overload(NoneType, str)
  def qmlSourcePathFromBuildPath(
      mapper: Optional[QQmlJSResourceFileMapper],
      pathInBuildFolder: str,
  ) -> str:
    """
    Calls Qt's 'QString QQmlJSUtils::qmlSourcePathFromBuildPath(const
    QQmlJSResourceFileMapper *mapper, const QString &pathInBuildFolder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsutils.html#qmlSourcePathFromBuildPath

    Parameters
    ----------

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pathInBuildFolder : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSUtils::qmlSourcePathFromBuildPath(const
    #      QQmlJSResourceFileMapper *mapper, const QString
    #      &pathInBuildFolder)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSUtils26qmlSourcePathFromBuildPathEPK24QQmlJSResou'
        'rceFileMapperRK7QString',
        CuteMixin._addressOf(mapper), pathInBuildFolder,
    )

  @staticmethod
  @overload(QQmlJSResourceFileMapper, str)
  @overload(NoneType, str)
  def qmlBuildPathFromSourcePath(
      mapper: Optional[QQmlJSResourceFileMapper],
      pathInBuildFolder: str,
  ) -> str:
    """
    Calls Qt's 'QString QQmlJSUtils::qmlBuildPathFromSourcePath(const
    QQmlJSResourceFileMapper *mapper, const QString &pathInBuildFolder)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsutils.html#qmlBuildPathFromSourcePath

    Parameters
    ----------

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pathInBuildFolder : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSUtils::qmlBuildPathFromSourcePath(const
    #      QQmlJSResourceFileMapper *mapper, const QString
    #      &pathInBuildFolder)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSUtils26qmlBuildPathFromSourcePathEPK24QQmlJSResou'
        'rceFileMapperRK7QString',
        CuteMixin._addressOf(mapper), pathInBuildFolder,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSUtils'

  #  Qt's '~QQmlJSUtils()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlJSUtils behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlJSUtilsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSUtils:
    """
    Gives a new QQmlJSUtils made by Qt's copy constructor: a C++ QQmlJSUtils
    of its own, which Python owns, holding what this one holds.
    """
    return QQmlJSUtils(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSUtils:
    """As '__copy__': C++ copies a QQmlJSUtils whole."""
    return QQmlJSUtils(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSUtils::QQmlJSUtils()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsutils.html#QQmlJSUtils
    """
    #  QQmlJSUtils::QQmlJSUtils()
    self._noteCreation(QQmlJSUtils, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSUtilsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSUtils) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSUtils::QQmlJSUtils(const
    QQmlJSUtils &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsutils.html#QQmlJSUtils

    Parameters
    ----------

    other : QQmlJSUtils
      Passed on as a value: Qt reads the C++ QQmlJSUtils, which stays
      Python's own.
    """
    #  QQmlJSUtils::QQmlJSUtils(const QQmlJSUtils &other)
    self._noteCreation(QQmlJSUtils, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSUtilsC1ERKS_',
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
  def changeHandlerProperty(*__, **_) -> Never:
    """
    Qt's 'std::optional<QQmlJSMetaProperty>
    QQmlJSUtils::changeHandlerProperty(const QQmlJSScope::ConstPtr &scope,
    QStringView signalName)': names 'QQmlJSScope::ConstPtr', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.changeHandlerProperty' has no cute function yet. Qt's "
        "'std::optional<QQmlJSMetaProperty> "
        "QQmlJSUtils::changeHandlerProperty(const QQmlJSScope::ConstPtr "
        "&scope, QStringView signalName)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def cleanPaths(*__, **_) -> Never:
    """
    Qt's 'QStringList QQmlJSUtils::cleanPaths(QStringList &&paths)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.cleanPaths' has no cute function yet. Qt's "
        "'QStringList QQmlJSUtils::cleanPaths(QStringList &&paths)': takes "
        "a type Python has no way to hand over yet.")

  @staticmethod
  def deduplicate(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::deduplicate': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.deduplicate' has no cute function yet. Qt's "
        "'QQmlJSUtils::deduplicate': a template: a pattern and no single "
        "function.")

  @staticmethod
  def escapeString(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::escapeString': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.escapeString' has no cute function yet. Qt's "
        "'QQmlJSUtils::escapeString': a template: a pattern and no single "
        "function.")

  @staticmethod
  def fileSelectorFor(*__, **_) -> Never:
    """
    Qt's 'QString QQmlJSUtils::fileSelectorFor(const QQmlJSScope::ConstPtr
    &scope1)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.fileSelectorFor' has no cute function yet. Qt's "
        "'QString QQmlJSUtils::fileSelectorFor(const QQmlJSScope::ConstPtr "
        "&scope1)': names 'QQmlJSScope::ConstPtr', which has no cute class "
        "yet.")

  @staticmethod
  def getScopeName(*__, **_) -> Never:
    """
    Qt's 'QString QQmlJSUtils::getScopeName(const QQmlJSScope::ConstPtr
    &scope, QQmlJSScope::ScopeType type)': names 'QQmlJSScope::ConstPtr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.getScopeName' has no cute function yet. Qt's 'QString "
        "QQmlJSUtils::getScopeName(const QQmlJSScope::ConstPtr &scope, "
        "QQmlJSScope::ScopeType type)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def hasCompositeBase(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSUtils::hasCompositeBase(const QQmlJSScope::ConstPtr
    &scope)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.hasCompositeBase' has no cute function yet. Qt's "
        "'bool QQmlJSUtils::hasCompositeBase(const QQmlJSScope::ConstPtr "
        "&scope)': names 'QQmlJSScope::ConstPtr', which has no cute class "
        "yet.")

  @staticmethod
  def propertyFromChangedHandler(*__, **_) -> Never:
    """
    Qt's 'std::optional<QQmlJSMetaProperty>
    QQmlJSUtils::propertyFromChangedHandler(const QQmlJSScope::ConstPtr
    &scope, QStringView changedHandler)': names 'QQmlJSScope::ConstPtr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.propertyFromChangedHandler' has no cute function yet. "
        "Qt's 'std::optional<QQmlJSMetaProperty> "
        "QQmlJSUtils::propertyFromChangedHandler(const "
        "QQmlJSScope::ConstPtr &scope, QStringView changedHandler)': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def resolveAlias(*__, **_) -> Never:
    """
    - Qt's 'ResolvedAlias QQmlJSUtils::resolveAlias(const QQmlJSTypeResolver
      *typeResolver, const QQmlJSMetaProperty &property, const
      QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor &visitor)':
      names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    - Qt's 'ResolvedAlias QQmlJSUtils::resolveAlias(const QQmlJSScopesById
      &idScopes, const QQmlJSMetaProperty &property, const
      QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor &visitor)':
      names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.resolveAlias' has no cute function yet. Qt's "
        "'ResolvedAlias QQmlJSUtils::resolveAlias(const QQmlJSTypeResolver "
        "*typeResolver, const QQmlJSMetaProperty &property, const "
        "QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor "
        "&visitor)': names 'QQmlJSScope::ConstPtr', which has no cute class "
        "yet. Qt's 'ResolvedAlias QQmlJSUtils::resolveAlias(const "
        "QQmlJSScopesById &idScopes, const QQmlJSMetaProperty &property, "
        "const QQmlJSScope::ConstPtr &owner, const AliasResolutionVisitor "
        "&visitor)': names 'QQmlJSScope::ConstPtr', which has no cute class "
        "yet.")

  @staticmethod
  def searchBaseAndExtensionTypes(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::searchBaseAndExtensionTypes': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.searchBaseAndExtensionTypes' has no cute function "
        "yet. Qt's 'QQmlJSUtils::searchBaseAndExtensionTypes': a template: "
        "a pattern and no single function.")

  @staticmethod
  def sourceDirectoryPath(*__, **_) -> Never:
    """
    Qt's 'std::variant<QString, QQmlJS::DiagnosticMessage>
    QQmlJSUtils::sourceDirectoryPath(const QQmlJSImporter *importer, const
    QString &buildDirectoryPath)': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.sourceDirectoryPath' has no cute function yet. Qt's "
        "'std::variant<QString, QQmlJS::DiagnosticMessage> "
        "QQmlJSUtils::sourceDirectoryPath(const QQmlJSImporter *importer, "
        "const QString &buildDirectoryPath)': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def toLiteral(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::toLiteral': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.toLiteral' has no cute function yet. Qt's "
        "'QQmlJSUtils::toLiteral': a template: a pattern and no single "
        "function.")

  @staticmethod
  def traverseFollowingMetaObjectHierarchy(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::traverseFollowingMetaObjectHierarchy': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.traverseFollowingMetaObjectHierarchy' has no cute "
        "function yet. Qt's "
        "'QQmlJSUtils::traverseFollowingMetaObjectHierarchy': a template: a "
        "pattern and no single function.")

  @staticmethod
  def traverseFollowingQmlIrObjectStructure(*__, **_) -> Never:
    """
    Qt's 'QQmlJSUtils::traverseFollowingQmlIrObjectStructure': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlJSUtils.traverseFollowingQmlIrObjectStructure' has no cute "
        "function yet. Qt's "
        "'QQmlJSUtils::traverseFollowingQmlIrObjectStructure': a template: "
        "a pattern and no single function.")
