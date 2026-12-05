"""
LoadHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means LoadHelper to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlDataBlob, QQmlPrivate, QQmlTypeLoader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlComponentPrivate, QQmlType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlComponentPrivate = WAIT['QQmlComponentPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LoadHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's LoadHelper: a plain Python object standing in front
  of one C++ LoadHelper.

  What exists
  -----------

  Every function of Qt's LoadHelper that has a ritual and that Python can
  call so far, 10 names in all: 'type', 'mode', 'resolveTypeResult',
  'registerCallback', 'unregisterCallback', 'done', 'completed',
  'dataReceived', 'initializeFromCachedUnit', 'couldFindModule'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  LoadHelper that Python can read are attributes, 6 in all: 'm_uri',
  'm_typeName', 'm_type', 'm_callback', 'm_mode', 'm_resolveTypeResult'; see
  the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ LoadHelper is created at the first use, not by 'LoadHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ LoadHelper.
  """

  #  The enums Qt writes inside LoadHelper, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ResolveTypeResult(CuteNum, scoped=True):
    """
    The enum 'LoadHelper::ResolveTypeResult' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NoSuchModule = Kee[int](0)
    ModuleFound = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LoadHelper'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LoadHelper, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_uri = Field()
  m_typeName = Field()
  m_type = Field()
  m_callback = Field()
  m_mode = Field()
  m_resolveTypeResult = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_uri.GET
  def _getM_uri(self) -> str:
    """
    Reads Qt's data member 'QString LoadHelper::m_uri'.
    """
    #  reads the data member QString LoadHelper::m_uri
    return self.uglySide.call('ritual_get_10LoadHelper5m_uri')

  @m_typeName.GET
  def _getM_typeName(self) -> str:
    """
    Reads Qt's data member 'QString LoadHelper::m_typeName'.
    """
    #  reads the data member QString LoadHelper::m_typeName
    return self.uglySide.call('ritual_get_10LoadHelper10m_typeName')

  @m_type.GET
  def _getM_type(self) -> QQmlType:
    """
    Reads Qt's data member 'QQmlType LoadHelper::m_type' in place: what it
    gives stands for the member itself, and a change made through it changes
    this LoadHelper. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlType LoadHelper::m_type
    address = self.uglySide.call('ritual_get_10LoadHelper6m_type')
    from . import QQmlType
    return QQmlType._cuteInside(address, self)

  @m_callback.GET
  def _getM_callback(self) -> Optional[QQmlComponentPrivate]:
    """
    Reads Qt's data member 'QQmlComponentPrivate * LoadHelper::m_callback'.
    """
    #  reads the data member QQmlComponentPrivate * LoadHelper::m_callback
    address = self.uglySide.call('ritual_get_10LoadHelper10m_callback')
    from . import QQmlComponentPrivate
    return QQmlComponentPrivate._cuteAt(address)

  @m_mode.GET
  def _getM_mode(self) -> QQmlTypeLoader.Mode:
    """
    Reads Qt's data member 'QQmlTypeLoader::Mode LoadHelper::m_mode'.
    """
    #  reads the data member QQmlTypeLoader::Mode LoadHelper::m_mode
    return QQmlTypeLoader.Mode(self.uglySide.call(
        'ritual_get_10LoadHelper6m_mode',
    ))

  @m_resolveTypeResult.GET
  def _getM_resolveTypeResult(self) -> ResolveTypeResult:
    """
    Reads Qt's data member 'LoadHelper::ResolveTypeResult
    LoadHelper::m_resolveTypeResult'.
    """
    #  reads the data member ResolveTypeResult
    #      LoadHelper::m_resolveTypeResult
    return LoadHelper.ResolveTypeResult(self.uglySide.call(
        'ritual_get_10LoadHelper19m_resolveTypeResult',
    ))

  def type(self) -> QQmlType:
    """
    Calls Qt's 'QQmlType LoadHelper::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#type

    Returns
    -------

    QQmlType
      A new cute QQmlType around the copy Qt gave back. Python owns it.
    """
    #  QQmlType LoadHelper::type() const
    address = self.uglySide.call('ritual_ZNK10LoadHelper4typeEv')
    from . import QQmlType
    return QQmlType._cuteOwning(address)

  def mode(self) -> QQmlTypeLoader.Mode:
    """
    Calls Qt's 'QQmlTypeLoader::Mode LoadHelper::mode() const'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#mode

    Returns
    -------

    QQmlTypeLoader.Mode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlTypeLoader.Mode(number)' gives.
    """
    #  QQmlTypeLoader::Mode LoadHelper::mode() const
    return QQmlTypeLoader.Mode(self.uglySide.call(
        'ritual_ZNK10LoadHelper4modeEv',
    ))

  def resolveTypeResult(self) -> ResolveTypeResult:
    """
    Calls Qt's 'ResolveTypeResult LoadHelper::resolveTypeResult() const'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#resolveTypeResult

    Returns
    -------

    ResolveTypeResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ResolveTypeResult(number)' gives.
    """
    #  ResolveTypeResult LoadHelper::resolveTypeResult() const
    return LoadHelper.ResolveTypeResult(self.uglySide.call(
        'ritual_ZNK10LoadHelper17resolveTypeResultEv',
    ))

  def couldFindModule(self) -> bool:
    """
    Calls Qt's 'bool LoadHelper::couldFindModule() const'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#couldFindModule
    """
    #  bool LoadHelper::couldFindModule() const
    return self.uglySide.call('ritual_ZNK10LoadHelper15couldFindModuleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_uri.SET
  def _setM_uri(self, value: str) -> None:
    """
    Writes Qt's data member 'QString LoadHelper::m_uri'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_uri', value, str)
    #  writes the data member QString LoadHelper::m_uri
    self.uglySide.call('ritual_set_10LoadHelper5m_uri', value)

  @m_typeName.SET
  def _setM_typeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString LoadHelper::m_typeName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_typeName', value, str)
    #  writes the data member QString LoadHelper::m_typeName
    self.uglySide.call('ritual_set_10LoadHelper10m_typeName', value)

  @m_type.SET
  def _setM_type(self, value: QQmlType) -> None:
    """
    Writes Qt's data member 'QQmlType LoadHelper::m_type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QQmlType
    if not isinstance(value, QQmlType):
      raise TypeException('m_type', value, QQmlType)
    #  writes the data member QQmlType LoadHelper::m_type
    self.uglySide.call(
        'ritual_set_10LoadHelper6m_type', self._valueOf(value),
    )

  @m_callback.SET
  def _setM_callback(self, value: QQmlComponentPrivate) -> None:
    """
    Writes Qt's data member 'QQmlComponentPrivate * LoadHelper::m_callback'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlComponentPrivate
    if not isinstance(value, (QQmlComponentPrivate, NoneType)):
      raise TypeException(
          'm_callback', value, QQmlComponentPrivate, NoneType)
    #  writes the data member QQmlComponentPrivate * LoadHelper::m_callback
    self.uglySide.call(
        'ritual_set_10LoadHelper10m_callback', self._addressOf(value),
    )

  @m_mode.SET
  def _setM_mode(self, value: QQmlTypeLoader.Mode) -> None:
    """
    Writes Qt's data member 'QQmlTypeLoader::Mode LoadHelper::m_mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlTypeLoader.Mode):
      raise TypeException('m_mode', value, QQmlTypeLoader.Mode)
    #  writes the data member QQmlTypeLoader::Mode LoadHelper::m_mode
    self.uglySide.call('ritual_set_10LoadHelper6m_mode', value.value)

  @m_resolveTypeResult.SET
  def _setM_resolveTypeResult(self, value: ResolveTypeResult) -> None:
    """
    Writes Qt's data member 'LoadHelper::ResolveTypeResult
    LoadHelper::m_resolveTypeResult'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, LoadHelper.ResolveTypeResult):
      raise TypeException(
          'm_resolveTypeResult', value, LoadHelper.ResolveTypeResult)
    #  writes the data member ResolveTypeResult
    #      LoadHelper::m_resolveTypeResult
    self.uglySide.call(
        'ritual_set_10LoadHelper19m_resolveTypeResult', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlTypeLoader, str, str, QQmlTypeLoader.Mode)
  @overload(NoneType, str, str, QQmlTypeLoader.Mode)
  def __init__(
      self,
      loader: Optional[QQmlTypeLoader],
      uri: str,
      typeName: str,
      mode: QQmlTypeLoader.Mode,
  ) -> None:
    """
    Notes what was given, for Qt's 'LoadHelper::LoadHelper(QQmlTypeLoader
    *loader, QAnyStringView uri, QAnyStringView typeName,
    QQmlTypeLoader::Mode mode)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#LoadHelper

    Parameters
    ----------

    loader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    mode : QQmlTypeLoader.Mode
      Passed on as its number.
    """
    #  LoadHelper::LoadHelper(QQmlTypeLoader *loader, QAnyStringView uri,
    #      QAnyStringView typeName, QQmlTypeLoader::Mode mode)
    self._noteCreation(LoadHelper, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN10LoadHelperC1EP14QQmlTypeLoader14QAnyStringViewS2_NS0_4M'
        'odeE',
        self._addressOf(loader), uri, typeName, mode.value,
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

  @overload(QQmlComponentPrivate)
  @overload(NoneType)
  def registerCallback(
      self,
      callback: Optional[QQmlComponentPrivate],
  ) -> None:
    """
    Calls Qt's 'void LoadHelper::registerCallback(QQmlComponentPrivate
    *callback)'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#registerCallback

    Parameters
    ----------

    callback : Optional[QQmlComponentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LoadHelper::registerCallback(QQmlComponentPrivate *callback)
    self.uglySide.call(
        'ritual_ZN10LoadHelper16registerCallbackEP20QQmlComponentPrivate',
        self._addressOf(callback),
    )

  @overload(QQmlComponentPrivate)
  @overload(NoneType)
  def unregisterCallback(
      self,
      callback: Optional[QQmlComponentPrivate],
  ) -> None:
    """
    Calls Qt's 'void LoadHelper::unregisterCallback(QQmlComponentPrivate
    *callback)'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#unregisterCallback

    Parameters
    ----------

    callback : Optional[QQmlComponentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LoadHelper::unregisterCallback(QQmlComponentPrivate *callback)
    self.uglySide.call(
        'ritual_ZN10LoadHelper18unregisterCallbackEP20QQmlComponentPrivate',
        self._addressOf(callback),
    )

  def done(self) -> None:
    """
    Calls Qt's 'void LoadHelper::done()'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#done
    """
    #  void LoadHelper::done()
    self.uglySide.call('ritual_ZN10LoadHelper4doneEv')

  def completed(self) -> None:
    """
    Calls Qt's 'void LoadHelper::completed()'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#completed
    """
    #  void LoadHelper::completed()
    self.uglySide.call('ritual_ZN10LoadHelper9completedEv')

  @overload(QQmlDataBlob.SourceCodeData)
  def dataReceived(self, a0: QQmlDataBlob.SourceCodeData) -> None:
    """
    Calls Qt's 'void LoadHelper::dataReceived(const SourceCodeData &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/loadhelper.html#dataReceived

    Parameters
    ----------

    a0 : QQmlDataBlob.SourceCodeData
      Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
      which stays Python's own.
    """
    #  void LoadHelper::dataReceived(const SourceCodeData &a0)
    self.uglySide.call(
        'ritual_ZN10LoadHelper12dataReceivedERKN12QQmlDataBlob14SourceCodeD'
        'ataE',
        self._valueOf(a0),
    )

  @overload(WAIT['QQmlPrivate.CachedQmlUnit'])
  @overload(NoneType)
  def initializeFromCachedUnit(
      self,
      a0: Optional[QQmlPrivate.CachedQmlUnit],
  ) -> None:
    """
    Calls Qt's 'void LoadHelper::initializeFromCachedUnit(const
    QQmlPrivate::CachedQmlUnit *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/loadhelper.html#initializeFromCachedUnit

    Parameters
    ----------

    a0 : Optional[QQmlPrivate.CachedQmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LoadHelper::initializeFromCachedUnit(const
    #      QQmlPrivate::CachedQmlUnit *a0)
    self.uglySide.call(
        'ritual_ZN10LoadHelper24initializeFromCachedUnitEPKN11QQmlPrivate13'
        'CachedQmlUnitE',
        self._addressOf(a0),
    )
