"""
SignalHandlerResolver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypecompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means SignalHandlerResolver to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QQmlCompilePass, QQmlPropertyCache, QQmlPropertyResolver, QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlTypeCompiler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlTypeCompiler = WAIT['QQmlTypeCompiler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SignalHandlerResolver(QQmlCompilePass):
  """
  The cute side of Qt's SignalHandlerResolver: a plain Python object standing
  in front of one C++ SignalHandlerResolver.

  It is built on the cute 'QQmlCompilePass', as Qt's SignalHandlerResolver is
  built on Qt's QQmlCompilePass, and has everything that class has.

  C++ hands a SignalHandlerResolver around as a copy, so every C++
  SignalHandlerResolver behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SignalHandlerResolver that has a ritual and that
  Python can call so far, 2 names in all: 'tr',
  'resolveSignalHandlerExpressions'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's SignalHandlerResolver that Python
  can read are attributes, 5 in all: 'typeLoader', 'qmlObjects', 'imports',
  'customParsers', 'propertyCaches'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SignalHandlerResolver::~SignalHandlerResolver()': the destructor:
    Python removes its C++ SignalHandlerResolver by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ SignalHandlerResolver is created at the first use, not by
    'SignalHandlerResolver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SignalHandlerResolver back gives a copy the ritual
    made for Python, in a new cute SignalHandlerResolver.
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
    Calls Qt's 'QString SignalHandlerResolver::tr(const char *sourceText,
    const char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/signalhandlerresolver.html#tr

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
    #  QString SignalHandlerResolver::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN21SignalHandlerResolver2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SignalHandlerResolver'

  #  What C++ makes a SignalHandlerResolver of, unasked, where a
  #  SignalHandlerResolver is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  SignalHandlerResolver is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlTypeCompiler',)

  #  Qt's '~SignalHandlerResolver()'. Naming it makes this a value class:
  #  Python owns every C++ SignalHandlerResolver behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21SignalHandlerResolverD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SignalHandlerResolver, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  typeLoader = Field()
  qmlObjects = Field()
  imports = Field()
  customParsers = Field()
  propertyCaches = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeLoader.GET
  def _getTypeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Reads Qt's data member 'QQmlTypeLoader *
    SignalHandlerResolver::typeLoader'.
    """
    #  reads the data member QQmlTypeLoader *
    #      SignalHandlerResolver::typeLoader
    address = self.uglySide.call(
        'ritual_get_21SignalHandlerResolver10typeLoader',
    )
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  @qmlObjects.GET
  def _getQmlObjects(self) -> QList[QmlIR.Object]:
    """
    Reads Qt's data member 'const QList<QmlIR::Object *> &
    SignalHandlerResolver::qmlObjects'.
    """
    #  reads the data member const QList<QmlIR::Object *> &
    #      SignalHandlerResolver::qmlObjects
    address = self.uglySide.call(
        'ritual_get_21SignalHandlerResolver10qmlObjects',
    )
    return QList[QmlIR.Object]._cuteOwning(address)

  @imports.GET
  def _getImports(self) -> Optional[QQmlImports]:
    """
    Reads Qt's data member 'const QQmlImports *
    SignalHandlerResolver::imports'.
    """
    #  reads the data member const QQmlImports *
    #      SignalHandlerResolver::imports
    address = self.uglySide.call(
        'ritual_get_21SignalHandlerResolver7imports',
    )
    from . import QQmlImports
    return QQmlImports._cuteAt(address)

  @customParsers.GET
  def _getCustomParsers(self) -> QHash[int, QQmlCustomParser]:
    """
    Reads Qt's data member 'const QHash<int, QQmlCustomParser *> &
    SignalHandlerResolver::customParsers'.
    """
    #  reads the data member const QHash<int, QQmlCustomParser *> &
    #      SignalHandlerResolver::customParsers
    address = self.uglySide.call(
        'ritual_get_21SignalHandlerResolver13customParsers',
    )
    from . import QQmlCustomParser
    return QHash[int, QQmlCustomParser]._cuteOwning(address)

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector *
    SignalHandlerResolver::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector *const
    #      SignalHandlerResolver::propertyCaches
    address = self.uglySide.call(
        'ritual_get_21SignalHandlerResolver14propertyCaches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @typeLoader.SET
  def _setTypeLoader(self, value: QQmlTypeLoader) -> None:
    """
    Writes Qt's data member 'QQmlTypeLoader *
    SignalHandlerResolver::typeLoader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlTypeLoader
    if not isinstance(value, (QQmlTypeLoader, NoneType)):
      raise TypeException('typeLoader', value, QQmlTypeLoader, NoneType)
    #  writes the data member QQmlTypeLoader *
    #      SignalHandlerResolver::typeLoader
    self.uglySide.call(
        'ritual_set_21SignalHandlerResolver10typeLoader',
        self._addressOf(value),
    )

  @imports.SET
  def _setImports(self, value: QQmlImports) -> None:
    """
    Writes Qt's data member 'const QQmlImports *
    SignalHandlerResolver::imports'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlImports
    if not isinstance(value, (QQmlImports, NoneType)):
      raise TypeException('imports', value, QQmlImports, NoneType)
    #  writes the data member const QQmlImports *
    #      SignalHandlerResolver::imports
    self.uglySide.call(
        'ritual_set_21SignalHandlerResolver7imports', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SignalHandlerResolver:
    """
    Gives a new SignalHandlerResolver made by Qt's copy constructor: a C++
    SignalHandlerResolver of its own, which Python owns, holding what this
    one holds.
    """
    return SignalHandlerResolver(self)

  def __deepcopy__(self, memo: dict) -> SignalHandlerResolver:
    """As '__copy__': C++ copies a SignalHandlerResolver whole."""
    return SignalHandlerResolver(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeCompiler)
  @overload(NoneType)
  def __init__(self, typeCompiler: Optional[QQmlTypeCompiler]) -> None:
    """
    Notes what was given, for Qt's
    'SignalHandlerResolver::SignalHandlerResolver(QQmlTypeCompiler
    *typeCompiler)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/signalhandlerresolver.html#SignalHandlerResolver

    Parameters
    ----------

    typeCompiler : Optional[QQmlTypeCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  SignalHandlerResolver::SignalHandlerResolver(QQmlTypeCompiler
    #      *typeCompiler)
    self._noteCreation(SignalHandlerResolver, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21SignalHandlerResolverC1EP16QQmlTypeCompiler',
        self._addressOf(typeCompiler),
    ))

  @overload(THIS)
  def __init__(self, other: SignalHandlerResolver) -> None:
    """
    Notes what was given, for Qt's
    'SignalHandlerResolver::SignalHandlerResolver(const SignalHandlerResolver
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/signalhandlerresolver.html#SignalHandlerResolver

    Parameters
    ----------

    other : SignalHandlerResolver
      Passed on as a value: Qt reads the C++ SignalHandlerResolver, which
      stays Python's own.
    """
    #  SignalHandlerResolver::SignalHandlerResolver(const
    #      SignalHandlerResolver &other)
    self._noteCreation(SignalHandlerResolver, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21SignalHandlerResolverC1ERKS_',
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

  @overload()
  def resolveSignalHandlerExpressions(self) -> bool:
    """
    Calls Qt's 'bool
    SignalHandlerResolver::resolveSignalHandlerExpressions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/signalhandlerresolver.html
    """
    #  bool SignalHandlerResolver::resolveSignalHandlerExpressions()
    return self.uglySide.call(
        'ritual_ZN21SignalHandlerResolver31resolveSignalHandlerExpressionsE'
        'v',
    )

  @overload(WAIT['QmlIR.Object'], str, QQmlPropertyCache.ConstPtr)
  @overload(NoneType, str, QQmlPropertyCache.ConstPtr)
  @overload(
      WAIT['QmlIR.Object'], str, QQmlPropertyCache.ConstPtr,
      QQmlPropertyResolver.RevisionCheck,
  )
  @overload(
      NoneType, str, QQmlPropertyCache.ConstPtr,
      QQmlPropertyResolver.RevisionCheck,
  )
  def resolveSignalHandlerExpressions(
      self,
      obj: Optional[QmlIR.Object],
      typeName: str,
      propertyCache: QQmlPropertyCache.ConstPtr,
      revisionCheck: QQmlPropertyResolver.RevisionCheck = (
          QQmlPropertyResolver.RevisionCheck.CheckRevision),
  ) -> bool:
    """
    Calls Qt's 'bool
    SignalHandlerResolver::resolveSignalHandlerExpressions(const
    QmlIR::Object *obj, const QString &typeName, const
    QQmlPropertyCache::ConstPtr &propertyCache,
    QQmlPropertyResolver::RevisionCheck revisionCheck)'.

    Qt's own words:
    https://doc.qt.io/qt-6/signalhandlerresolver.html

    Parameters
    ----------

    obj : Optional[QmlIR.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    propertyCache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.

    revisionCheck : QQmlPropertyResolver.RevisionCheck
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlPropertyResolver.RevisionCheck.CheckRevision.
    """
    #  bool SignalHandlerResolver::resolveSignalHandlerExpressions(const
    #      QmlIR::Object *obj, const QString &typeName, const
    #      QQmlPropertyCache::ConstPtr &propertyCache,
    #      QQmlPropertyResolver::RevisionCheck revisionCheck)
    return self.uglySide.call(
        'ritual_ZN21SignalHandlerResolver31resolveSignalHandlerExpressionsE'
        'PKN5QmlIR6ObjectERK7QStringRKN17QQmlPropertyCache8ConstPtrEN20QQml'
        'PropertyResolver13RevisionCheckE',
        self._addressOf(obj), typeName, self._valueOf(propertyCache),
        revisionCheck.value,
    )
