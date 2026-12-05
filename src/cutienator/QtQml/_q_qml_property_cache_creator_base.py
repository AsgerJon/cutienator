"""
QQmlPropertyCacheCreatorBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertycachecreator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlPropertyCacheCreatorBase to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import OverrideSemantics, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyCacheCreatorBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyCacheCreatorBase: a plain Python object
  standing in front of one C++ QQmlPropertyCacheCreatorBase.

  C++ hands a QQmlPropertyCacheCreatorBase around as a copy, so every C++
  QQmlPropertyCacheCreatorBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyCacheCreatorBase that has a ritual and
  that Python can call so far, 6 names in all: 'tr',
  'metaTypeForPropertyType', 'listTypeForPropertyType',
  'propertyTypeForMetaType', 'canCreateClassNameTypeByUrl', 'explain'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyCacheCreatorBase::~QQmlPropertyCacheCreatorBase()': the
    destructor: Python removes its C++ QQmlPropertyCacheCreatorBase by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 leans on
  'QQmlPropertyCacheCreatorBase.

  What to expect
  --------------

  - The C++ QQmlPropertyCacheCreatorBase is created at the first use, not by
    'QQmlPropertyCacheCreatorBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyCacheCreatorBase back gives a copy the
    ritual made for Python, in a new cute QQmlPropertyCacheCreatorBase.
  - Each name of Qt's QQmlPropertyCacheCreatorBase that has no cute function
    yet, 'createClassNameForInlineComponent', 'createClassNameTypeByUrl',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The classes Qt writes inside QQmlPropertyCacheCreatorBase, each a class
  #  in here as in C++.

  class IncrementalResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlPropertyCacheCreatorBase::IncrementalResult: a
    plain Python object standing in front of one C++
    QQmlPropertyCacheCreatorBase::IncrementalResult.

    C++ hands a QQmlPropertyCacheCreatorBase::IncrementalResult around as a
    copy, so every C++ QQmlPropertyCacheCreatorBase::IncrementalResult behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlPropertyCacheCreatorBase::IncrementalResult yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QQmlPropertyCacheCreatorBase::IncrementalResult that Python can
    read are attributes, 3 in all: 'error', 'canResume', 'processedRoot'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlPropertyCacheCreatorBase::IncrementalResult::~IncrementalResult(
      )': the destructor: Python removes its C++
      QQmlPropertyCacheCreatorBase::IncrementalResult by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQmlPropertyCacheCreatorBase::IncrementalResult is created at
      the first use, not by
      'QQmlPropertyCacheCreatorBase::IncrementalResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlPropertyCacheCreatorBase::IncrementalResult
      back gives a copy the ritual made for Python, in a new cute
      QQmlPropertyCacheCreatorBase::IncrementalResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlPropertyCacheCreatorBase::IncrementalResult'

    #  Qt's '~QQmlPropertyCacheCreatorBase::IncrementalResult()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQmlPropertyCacheCreatorBase::IncrementalResult behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQmlPropertyCacheCreatorBase::IncrementalResult, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    error = Field()
    canResume = Field()
    processedRoot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @error.GET
    def _getError(self) -> QQmlError:
      """
      Reads Qt's data member 'QQmlError
      QQmlPropertyCacheCreatorBase::IncrementalResult::error' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQmlPropertyCacheCreatorBase::IncrementalResult. It keeps
      this object alive while it is held.
      """
      #  reads the data member QQmlError
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::error
      address = self.uglySide.call(
          'ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult5err'
          'or',
      )
      from . import QQmlError
      return QQmlError._cuteInside(address, self)

    @canResume.GET
    def _getCanResume(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume'.
      """
      #  reads the data member bool
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume
      return self.uglySide.call(
          'ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult9can'
          'Resume',
      )

    @processedRoot.GET
    def _getProcessedRoot(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot'.
      """
      #  reads the data member int
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot
      return self.uglySide.call(
          'ritual_get_28QQmlPropertyCacheCreatorBase17IncrementalResult13pr'
          'ocessedRoot',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @error.SET
    def _setError(self, value: QQmlError) -> None:
      """
      Writes Qt's data member 'QQmlError
      QQmlPropertyCacheCreatorBase::IncrementalResult::error'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQmlError
      if not isinstance(value, QQmlError):
        raise TypeException('error', value, QQmlError)
      #  writes the data member QQmlError
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::error
      self.uglySide.call(
          'ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult5err'
          'or',
          self._valueOf(value),
      )

    @canResume.SET
    def _setCanResume(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('canResume', value, bool)
      #  writes the data member bool
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::canResume
      self.uglySide.call(
          'ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult9can'
          'Resume',
          value,
      )

    @processedRoot.SET
    def _setProcessedRoot(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('processedRoot', value, int)
      #  writes the data member int
      #      QQmlPropertyCacheCreatorBase::IncrementalResult::processedRoot
      self.uglySide.call(
          'ritual_set_28QQmlPropertyCacheCreatorBase17IncrementalResult13pr'
          'ocessedRoot',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IncrementalResult:
      """
      Gives a new QQmlPropertyCacheCreatorBase::IncrementalResult made by
      Qt's copy constructor: a C++
      QQmlPropertyCacheCreatorBase::IncrementalResult of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlPropertyCacheCreatorBase.IncrementalResult(self)

    def __deepcopy__(self, memo: dict) -> IncrementalResult:
      """As '__copy__': C++ copies a QQmlPropertyCacheCreatorBase::IncrementalResult whole."""
      return QQmlPropertyCacheCreatorBase.IncrementalResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlPropertyCacheCreatorBase::IncrementalResult::IncrementalResult()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase-incrementalresult.html
      """
      #  QQmlPropertyCacheCreatorBase::IncrementalResult::IncrementalResult()
      self._noteCreation(
          QQmlPropertyCacheCreatorBase.IncrementalResult,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlPropertyCacheCreatorBase.IncrementalResult,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlPropertyCacheCreatorBase::IncrementalResult::IncrementalResult(
      const QQmlPropertyCacheCreatorBase::IncrementalResult &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase-incrementalresult.html

      Parameters
      ----------

      other : QQmlPropertyCacheCreatorBase.IncrementalResult
        Passed on as a value: Qt reads the C++
        QQmlPropertyCacheCreatorBase::IncrementalResult, which stays Python's
        own.
      """
      #  QQmlPropertyCacheCreatorBase::IncrementalResult::
      #      IncrementalResult(const
      #      QQmlPropertyCacheCreatorBase::IncrementalResult &other)
      self._noteCreation(
          QQmlPropertyCacheCreatorBase.IncrementalResult,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN28QQmlPropertyCacheCreatorBase17IncrementalResultC1'
              'ERKS0_',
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
    Calls Qt's 'QString QQmlPropertyCacheCreatorBase::tr(const char
    *sourceText, const char *disambiguation, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html#tr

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
    #  QString QQmlPropertyCacheCreatorBase::tr(const char *sourceText, const
    #      char *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN28QQmlPropertyCacheCreatorBase2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  @overload(QV4.CompiledData.CommonType)
  def metaTypeForPropertyType(
      type: QV4.CompiledData.CommonType,
  ) -> Optional[QMetaType]:
    """
    Calls Qt's 'std::optional<QMetaType>
    QQmlPropertyCacheCreatorBase::metaTypeForPropertyType(QV4::
    CompiledData::CommonType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html

    Parameters
    ----------

    type : QV4.CompiledData.CommonType
      Passed on as its number.

    Returns
    -------

    Optional[QMetaType]
      A new cute QMetaType around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QMetaType>
    #      QQmlPropertyCacheCreatorBase::metaTypeForPropertyType(QV4::
    #      CompiledData::CommonType type)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN28QQmlPropertyCacheCreatorBase23metaTypeForPropertyTypeEN'
        '3QV412CompiledData10CommonTypeE',
        type.value,
    )
    if address is None:
      return None
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  @staticmethod
  @overload(QV4.CompiledData.CommonType)
  def listTypeForPropertyType(
      type: QV4.CompiledData.CommonType,
  ) -> Optional[QMetaType]:
    """
    Calls Qt's 'std::optional<QMetaType>
    QQmlPropertyCacheCreatorBase::listTypeForPropertyType(QV4::
    CompiledData::CommonType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html

    Parameters
    ----------

    type : QV4.CompiledData.CommonType
      Passed on as its number.

    Returns
    -------

    Optional[QMetaType]
      A new cute QMetaType around the copy Qt gave back. Python owns it. None
      where Qt gave back none.
    """
    #  std::optional<QMetaType>
    #      QQmlPropertyCacheCreatorBase::listTypeForPropertyType(QV4::
    #      CompiledData::CommonType type)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN28QQmlPropertyCacheCreatorBase23listTypeForPropertyTypeEN'
        '3QV412CompiledData10CommonTypeE',
        type.value,
    )
    if address is None:
      return None
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  @staticmethod
  @overload(QMetaType)
  def propertyTypeForMetaType(
      metaType: QMetaType,
  ) -> QV4.CompiledData.CommonType:
    """
    Calls Qt's 'QV4::CompiledData::CommonType
    QQmlPropertyCacheCreatorBase::propertyTypeForMetaType(QMetaType
    metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    QV4.CompiledData.CommonType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QV4.CompiledData.CommonType(number)' gives.
    """
    #  QV4::CompiledData::CommonType
    #      QQmlPropertyCacheCreatorBase::propertyTypeForMetaType(QMetaType
    #      metaType)
    return QV4.CompiledData.CommonType(Rituals.callFrom(
        'QtQml',
        'ritual_ZN28QQmlPropertyCacheCreatorBase23propertyTypeForMetaTypeE9'
        'QMetaType',
        CuteMixin._valueOf(metaType),
    ))

  @staticmethod
  @overload(QUrl)
  def canCreateClassNameTypeByUrl(url: QUrl) -> bool:
    """
    Calls Qt's 'bool
    QQmlPropertyCacheCreatorBase::canCreateClassNameTypeByUrl(const QUrl
    &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlPropertyCacheCreatorBase::canCreateClassNameTypeByUrl(const
    #      QUrl &url)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN28QQmlPropertyCacheCreatorBase27canCreateClassNameTypeByU'
        'rlERK4QUrl',
        CuteMixin._valueOf(url),
    )

  @staticmethod
  @overload(OverrideSemantics.Status)
  def explain(reason: OverrideSemantics.Status) -> str:
    """
    Calls Qt's 'QString
    QQmlPropertyCacheCreatorBase::explain(OverrideSemantics::Status reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html#explain

    Parameters
    ----------

    reason : OverrideSemantics.Status
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QQmlPropertyCacheCreatorBase::explain(OverrideSemantics::Status
    #      reason)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN28QQmlPropertyCacheCreatorBase7explainEN17OverrideSemanti'
        'cs6StatusE',
        reason.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyCacheCreatorBase'

  #  Qt's '~QQmlPropertyCacheCreatorBase()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPropertyCacheCreatorBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQmlPropertyCacheCreatorBaseD1Ev'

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

  def __copy__(self) -> QQmlPropertyCacheCreatorBase:
    """
    Gives a new QQmlPropertyCacheCreatorBase made by Qt's copy constructor: a
    C++ QQmlPropertyCacheCreatorBase of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlPropertyCacheCreatorBase(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyCacheCreatorBase:
    """As '__copy__': C++ copies a QQmlPropertyCacheCreatorBase whole."""
    return QQmlPropertyCacheCreatorBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCacheCreatorBase::QQmlPropertyCacheCreatorBase()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html
    """
    #  QQmlPropertyCacheCreatorBase::QQmlPropertyCacheCreatorBase()
    self._noteCreation(
        QQmlPropertyCacheCreatorBase, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28QQmlPropertyCacheCreatorBaseC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyCacheCreatorBase) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPropertyCacheCreatorBase::QQmlPropertyCacheCreatorBase(const
    QQmlPropertyCacheCreatorBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertycachecreatorbase.html

    Parameters
    ----------

    other : QQmlPropertyCacheCreatorBase
      Passed on as a value: Qt reads the C++ QQmlPropertyCacheCreatorBase,
      which stays Python's own.
    """
    #  QQmlPropertyCacheCreatorBase::QQmlPropertyCacheCreatorBase(const
    #      QQmlPropertyCacheCreatorBase &other)
    self._noteCreation(
        QQmlPropertyCacheCreatorBase, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN28QQmlPropertyCacheCreatorBaseC1ERKS_',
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
  def createClassNameForInlineComponent(*__, **_) -> Never:
    """
    Qt's 'QByteArray
    QQmlPropertyCacheCreatorBase::createClassNameForInlineComponent(const
    QUrl &url)': leans on 'QQmlPropertyCacheCreatorBase::classIndexCounter',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlPropertyCacheCreatorBase.createClassNameForInlineComponent' "
        "has no cute function yet. Qt's 'QByteArray "
        "QQmlPropertyCacheCreatorBase::createClassNameForInlineComponent(con"
        "st QUrl &url)': leans on "
        "'QQmlPropertyCacheCreatorBase::classIndexCounter', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def createClassNameTypeByUrl(*__, **_) -> Never:
    """
    Qt's 'QByteArray
    QQmlPropertyCacheCreatorBase::createClassNameTypeByUrl(const QUrl &url)':
    leans on 'QQmlPropertyCacheCreatorBase::classIndexCounter', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQmlPropertyCacheCreatorBase.createClassNameTypeByUrl' has no "
        "cute function yet. Qt's 'QByteArray "
        "QQmlPropertyCacheCreatorBase::createClassNameTypeByUrl(const QUrl "
        "&url)': leans on "
        "'QQmlPropertyCacheCreatorBase::classIndexCounter', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
