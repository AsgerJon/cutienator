"""
QQmlEnumTypeResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlEnumTypeResolver to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlCompilePass, QQmlPropertyCache, QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QQmlPropertyData, QQmlTypeCompiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlPropertyData = WAIT['QQmlPropertyData']
  QQmlTypeCompiler = WAIT['QQmlTypeCompiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlEnumTypeResolver(QQmlCompilePass):
  """
  The cute side of Qt's QQmlEnumTypeResolver: a plain Python object standing
  in front of one C++ QQmlEnumTypeResolver.

  It is built on the cute 'QQmlCompilePass', as Qt's QQmlEnumTypeResolver is
  built on Qt's QQmlCompilePass, and has everything that class has.

  C++ hands a QQmlEnumTypeResolver around as a copy, so every C++
  QQmlEnumTypeResolver behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlEnumTypeResolver that has a ritual and that
  Python can call so far, 5 names in all: 'tr', 'resolveEnumBindings',
  'assignEnumToBinding', 'tryQualifiedEnumAssignment', 'evaluateEnum'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlEnumTypeResolver that Python can read are attributes, 3 in all:
  'qmlObjects', 'propertyCaches', 'imports'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QQmlEnumTypeResolver::assignEnumToBinding(QmlIR::Binding
    *binding, const QString &enumName, int enumValue)': takes in Python what
    'bool QQmlEnumTypeResolver::assignEnumToBinding(QmlIR::Binding *binding,
    QStringView enumName, int enumValue)' takes.
  - Qt's 'QQmlEnumTypeResolver::~QQmlEnumTypeResolver()': the destructor:
    Python removes its C++ QQmlEnumTypeResolver by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlEnumTypeResolver is created at the first use, not by
    'QQmlEnumTypeResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlEnumTypeResolver back gives a copy the ritual
    made for Python, in a new cute QQmlEnumTypeResolver.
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
    Calls Qt's 'QString QQmlEnumTypeResolver::tr(const char *sourceText,
    const char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#tr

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
    #  QString QQmlEnumTypeResolver::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlEnumTypeResolver2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlEnumTypeResolver'

  #  What C++ makes a QQmlEnumTypeResolver of, unasked, where a
  #  QQmlEnumTypeResolver is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlEnumTypeResolver is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlTypeCompiler',)

  #  Qt's '~QQmlEnumTypeResolver()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlEnumTypeResolver behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlEnumTypeResolverD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlEnumTypeResolver, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  qmlObjects = Field()
  propertyCaches = Field()
  imports = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlObjects.GET
  def _getQmlObjects(self) -> QList[QmlIR.Object]:
    """
    Reads Qt's data member 'const QList<QmlIR::Object *> &
    QQmlEnumTypeResolver::qmlObjects'.
    """
    #  reads the data member const QList<QmlIR::Object *> &
    #      QQmlEnumTypeResolver::qmlObjects
    address = self.uglySide.call(
        'ritual_get_20QQmlEnumTypeResolver10qmlObjects',
    )
    return QList[QmlIR.Object]._cuteOwning(address)

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector *
    QQmlEnumTypeResolver::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector *const
    #      QQmlEnumTypeResolver::propertyCaches
    address = self.uglySide.call(
        'ritual_get_20QQmlEnumTypeResolver14propertyCaches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  @imports.GET
  def _getImports(self) -> Optional[QQmlImports]:
    """
    Reads Qt's data member 'const QQmlImports *
    QQmlEnumTypeResolver::imports'.
    """
    #  reads the data member const QQmlImports *
    #      QQmlEnumTypeResolver::imports
    address = self.uglySide.call('ritual_get_20QQmlEnumTypeResolver7imports')
    from . import QQmlImports
    return QQmlImports._cuteAt(address)

  @overload(str, str, str)
  def evaluateEnum(
      self,
      scope: str,
      enumName: str,
      enumValue: str,
  ) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QQmlEnumTypeResolver::evaluateEnum(const QString &scope,
    QStringView enumName, QStringView enumValue, bool *ok) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#evaluateEnum

    Parameters
    ----------

    scope : str
      Passed on as it is: a QString is made of it for the call.

    enumName : str
      Passed on as it is: a QString is made of it for the call.

    enumValue : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QQmlEnumTypeResolver::evaluateEnum(const QString &scope,
    #      QStringView enumName, QStringView enumValue, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK20QQmlEnumTypeResolver12evaluateEnumERK7QString11QString'
        'ViewS3_Pb',
        scope, enumName, enumValue, ctypes.addressof(ok),
    )
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @imports.SET
  def _setImports(self, value: QQmlImports) -> None:
    """
    Writes Qt's data member 'const QQmlImports *
    QQmlEnumTypeResolver::imports'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlImports
    if not isinstance(value, (QQmlImports, NoneType)):
      raise TypeException('imports', value, QQmlImports, NoneType)
    #  writes the data member const QQmlImports *
    #      QQmlEnumTypeResolver::imports
    self.uglySide.call(
        'ritual_set_20QQmlEnumTypeResolver7imports', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlEnumTypeResolver:
    """
    Gives a new QQmlEnumTypeResolver made by Qt's copy constructor: a C++
    QQmlEnumTypeResolver of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlEnumTypeResolver(self)

  def __deepcopy__(self, memo: dict) -> QQmlEnumTypeResolver:
    """As '__copy__': C++ copies a QQmlEnumTypeResolver whole."""
    return QQmlEnumTypeResolver(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeCompiler)
  @overload(NoneType)
  def __init__(self, typeCompiler: Optional[QQmlTypeCompiler]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlEnumTypeResolver::QQmlEnumTypeResolver(QQmlTypeCompiler
    *typeCompiler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#QQmlEnumTypeResolver

    Parameters
    ----------

    typeCompiler : Optional[QQmlTypeCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlEnumTypeResolver::QQmlEnumTypeResolver(QQmlTypeCompiler
    #      *typeCompiler)
    self._noteCreation(QQmlEnumTypeResolver, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlEnumTypeResolverC1EP16QQmlTypeCompiler',
        self._addressOf(typeCompiler),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlEnumTypeResolver) -> None:
    """
    Notes what was given, for Qt's
    'QQmlEnumTypeResolver::QQmlEnumTypeResolver(const QQmlEnumTypeResolver
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#QQmlEnumTypeResolver

    Parameters
    ----------

    other : QQmlEnumTypeResolver
      Passed on as a value: Qt reads the C++ QQmlEnumTypeResolver, which
      stays Python's own.
    """
    #  QQmlEnumTypeResolver::QQmlEnumTypeResolver(const QQmlEnumTypeResolver
    #      &other)
    self._noteCreation(QQmlEnumTypeResolver, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN20QQmlEnumTypeResolverC1ERKS_',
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

  def resolveEnumBindings(self) -> bool:
    """
    Calls Qt's 'bool QQmlEnumTypeResolver::resolveEnumBindings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#resolveEnumBindings
    """
    #  bool QQmlEnumTypeResolver::resolveEnumBindings()
    return self.uglySide.call(
        'ritual_ZN20QQmlEnumTypeResolver19resolveEnumBindingsEv',
    )

  @overload(WAIT['QmlIR.Binding'], str, int)
  @overload(NoneType, str, int)
  def assignEnumToBinding(
      self,
      binding: Optional[QmlIR.Binding],
      enumName: str,
      enumValue: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlEnumTypeResolver::assignEnumToBinding(QmlIR::Binding
    *binding, QStringView enumName, int enumValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html#assignEnumToBinding

    Parameters
    ----------

    binding : Optional[QmlIR.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    enumName : str
      Passed on as it is: a QString is made of it for the call.

    enumValue : int
      Passed on as it is.
    """
    #  bool QQmlEnumTypeResolver::assignEnumToBinding(QmlIR::Binding
    #      *binding, QStringView enumName, int enumValue)
    return self.uglySide.call(
        'ritual_ZN20QQmlEnumTypeResolver19assignEnumToBindingEPN5QmlIR7Bind'
        'ingE11QStringViewi',
        self._addressOf(binding), enumName, enumValue,
    )

  @overload(
      WAIT['QmlIR.Object'], QQmlPropertyCache.ConstPtr, QQmlPropertyData,
      WAIT['QmlIR.Binding'],
  )
  @overload(
      WAIT['QmlIR.Object'], QQmlPropertyCache.ConstPtr, QQmlPropertyData,
      NoneType,
  )
  @overload(
      WAIT['QmlIR.Object'], QQmlPropertyCache.ConstPtr, NoneType,
      WAIT['QmlIR.Binding'],
  )
  @overload(
      WAIT['QmlIR.Object'], QQmlPropertyCache.ConstPtr, NoneType, NoneType,
  )
  @overload(
      NoneType, QQmlPropertyCache.ConstPtr, QQmlPropertyData,
      WAIT['QmlIR.Binding'],
  )
  @overload(NoneType, QQmlPropertyCache.ConstPtr, QQmlPropertyData, NoneType)
  @overload(
      NoneType, QQmlPropertyCache.ConstPtr, NoneType, WAIT['QmlIR.Binding'],
  )
  @overload(NoneType, QQmlPropertyCache.ConstPtr, NoneType, NoneType)
  def tryQualifiedEnumAssignment(
      self,
      obj: Optional[QmlIR.Object],
      propertyCache: QQmlPropertyCache.ConstPtr,
      prop: Optional[QQmlPropertyData],
      binding: Optional[QmlIR.Binding],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlEnumTypeResolver::tryQualifiedEnumAssignment(const
    QmlIR::Object *obj, const QQmlPropertyCache::ConstPtr &propertyCache,
    const QQmlPropertyData *prop, QmlIR::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlenumtyperesolver.html

    Parameters
    ----------

    obj : Optional[QmlIR.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyCache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.

    prop : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QmlIR.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlEnumTypeResolver::tryQualifiedEnumAssignment(const
    #      QmlIR::Object *obj, const QQmlPropertyCache::ConstPtr
    #      &propertyCache, const QQmlPropertyData *prop, QmlIR::Binding
    #      *binding)
    return self.uglySide.call(
        'ritual_ZN20QQmlEnumTypeResolver26tryQualifiedEnumAssignmentEPKN5Qm'
        'lIR6ObjectERKN17QQmlPropertyCache8ConstPtrEPK16QQmlPropertyDataPNS'
        '0_7BindingE',
        self._addressOf(obj), self._valueOf(propertyCache),
        self._addressOf(prop), self._addressOf(binding),
    )
