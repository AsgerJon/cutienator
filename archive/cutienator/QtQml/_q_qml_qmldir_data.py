"""
QQmlQmldirData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldirdata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlQmldirData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlDataBlob, QQmlPrivate, QQmlTypeLoader, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlQmldirData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlQmldirData: a plain Python object standing in
  front of one C++ QQmlQmldirData.

  What exists
  -----------

  Every function of Qt's QQmlQmldirData that has a ritual and that Python can
  call so far, 4 names in all: 'content', 'importLocation', 'dataReceived',
  'initializeFromCachedUnit'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlQmldirData that Python can read
  are attributes, 1 in all: 'm_content'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlQmldirData::setPriority(Blob *a0, const PendingImportPtr
    &a1, int a2)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has
    no cute class yet.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlQmldirData is created at the first use, not by
    'QQmlQmldirData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlQmldirData.
  - Each name of Qt's QQmlQmldirData that has no cute function yet,
    'processImports', 'setPriority', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlQmldirData, each a class in here as in
  #  C++.

  class PrioritizedImport(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlQmldirData::PrioritizedImport: a plain Python
    object standing in front of one C++ QQmlQmldirData::PrioritizedImport.

    C++ hands a QQmlQmldirData::PrioritizedImport around as a copy, so every
    C++ QQmlQmldirData::PrioritizedImport behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlQmldirData::PrioritizedImport yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlQmldirData::PrioritizedImport that Python can read are attributes, 2
    in all: 'import_', 'priority'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlQmldirData::PrioritizedImport::~PrioritizedImport()': the
      destructor: Python removes its C++ QQmlQmldirData::PrioritizedImport by
      it, and has no other use for it.
    - Qt's 'writes the data member PendingImportPtr
      QQmlQmldirData::PrioritizedImport::import': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlQmldirData::PrioritizedImport is created at the first use,
      not by 'QQmlQmldirData::PrioritizedImport(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlQmldirData::PrioritizedImport back gives a copy
      the ritual made for Python, in a new cute
      QQmlQmldirData::PrioritizedImport.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlQmldirData::PrioritizedImport'

    #  Qt's '~QQmlQmldirData::PrioritizedImport()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlQmldirData::PrioritizedImport
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQmlQmldirData17PrioritizedImportD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlQmldirData::PrioritizedImport, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    import_ = Field()
    priority = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @import_.GET
    def _getImport_(self) -> Optional[QQmlTypeLoader.Blob.PendingImport]:
      """
      Reads Qt's data member 'PendingImportPtr
      QQmlQmldirData::PrioritizedImport::import'.
      """
      #  reads the data member PendingImportPtr
      #      QQmlQmldirData::PrioritizedImport::import
      address = self.uglySide.call(
          'ritual_get_14QQmlQmldirData17PrioritizedImport6import',
      )
      return QQmlTypeLoader.Blob.PendingImport._cuteShared(
          address,
          'QtQml',
          (
              'QQmlQmldirData_PrioritizedImport__ssp_QQmlTypeLoader_Blob_P'
              'endingImport'))

    @priority.GET
    def _getPriority(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlQmldirData::PrioritizedImport::priority'.
      """
      #  reads the data member int
      #      QQmlQmldirData::PrioritizedImport::priority
      return self.uglySide.call(
          'ritual_get_14QQmlQmldirData17PrioritizedImport8priority',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @priority.SET
    def _setPriority(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlQmldirData::PrioritizedImport::priority'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('priority', value, int)
      #  writes the data member int
      #      QQmlQmldirData::PrioritizedImport::priority
      self.uglySide.call(
          'ritual_set_14QQmlQmldirData17PrioritizedImport8priority', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrioritizedImport:
      """
      Gives a new QQmlQmldirData::PrioritizedImport made by Qt's copy
      constructor: a C++ QQmlQmldirData::PrioritizedImport of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlQmldirData.PrioritizedImport(self)

    def __deepcopy__(self, memo: dict) -> PrioritizedImport:
      """As '__copy__': C++ copies a QQmlQmldirData::PrioritizedImport whole."""
      return QQmlQmldirData.PrioritizedImport(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlQmldirData::PrioritizedImport::PrioritizedImport()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlqmldirdata-prioritizedimport.html
      """
      #  QQmlQmldirData::PrioritizedImport::PrioritizedImport()
      self._noteCreation(
          QQmlQmldirData.PrioritizedImport, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN14QQmlQmldirData17PrioritizedImportC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlQmldirData.PrioritizedImport) -> None:
      """
      Notes what was given, for Qt's
      'QQmlQmldirData::PrioritizedImport::PrioritizedImport(const
      QQmlQmldirData::PrioritizedImport &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlqmldirdata-prioritizedimport.html

      Parameters
      ----------

      other : QQmlQmldirData.PrioritizedImport
        Passed on as a value: Qt reads the C++
        QQmlQmldirData::PrioritizedImport, which stays Python's own.
      """
      #  QQmlQmldirData::PrioritizedImport::PrioritizedImport(const
      #      QQmlQmldirData::PrioritizedImport &other)
      self._noteCreation(
          QQmlQmldirData.PrioritizedImport, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN14QQmlQmldirData17PrioritizedImportC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlQmldirData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlQmldirData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_content = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_content.GET
  def _getM_content(self) -> str:
    """
    Reads Qt's data member 'QString QQmlQmldirData::m_content'.
    """
    #  reads the data member QString QQmlQmldirData::m_content
    return self.uglySide.call('ritual_get_14QQmlQmldirData9m_content')

  def content(self) -> str:
    """
    Calls Qt's 'const QString &QQmlQmldirData::content() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlqmldirdata.html#content

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QQmlQmldirData::content() const
    return self.uglySide.call('ritual_ZNK14QQmlQmldirData7contentEv')

  @overload(QQmlTypeLoader.Blob)
  @overload(NoneType)
  def importLocation(
      self,
      blob: Optional[QQmlTypeLoader.Blob],
  ) -> QV4.CompiledData.Location:
    """
    Calls Qt's 'QV4::CompiledData::Location
    QQmlQmldirData::importLocation(Blob *blob) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlqmldirdata.html#importLocation

    Parameters
    ----------

    blob : Optional[QQmlTypeLoader.Blob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QV4.CompiledData.Location
      A new cute QV4::CompiledData::Location around the copy Qt gave back.
      Python owns it.
    """
    #  QV4::CompiledData::Location QQmlQmldirData::importLocation(Blob *blob)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlQmldirData14importLocationEPN14QQmlTypeLoader4Blob'
        'E',
        self._addressOf(blob),
    )
    return QV4.CompiledData.Location._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_content.SET
  def _setM_content(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlQmldirData::m_content'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_content', value, str)
    #  writes the data member QString QQmlQmldirData::m_content
    self.uglySide.call('ritual_set_14QQmlQmldirData9m_content', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl, QQmlTypeLoader)
  @overload(QUrl, NoneType)
  def __init__(self, url: QUrl, loader: Optional[QQmlTypeLoader]) -> None:
    """
    Notes what was given, for Qt's 'QQmlQmldirData::QQmlQmldirData(const QUrl
    &a0, QQmlTypeLoader *a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlqmldirdata.html#QQmlQmldirData

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    loader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlQmldirData::QQmlQmldirData(const QUrl &a0, QQmlTypeLoader *a1)
    self._noteCreation(QQmlQmldirData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlQmldirDataC1ERK4QUrlP14QQmlTypeLoader',
        self._valueOf(url), self._addressOf(loader),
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

  @overload(QQmlDataBlob.SourceCodeData)
  def dataReceived(self, data: QQmlDataBlob.SourceCodeData) -> None:
    """
    Calls Qt's 'void QQmlQmldirData::dataReceived(const SourceCodeData &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlqmldirdata.html#dataReceived

    Parameters
    ----------

    data : QQmlDataBlob.SourceCodeData
      Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
      which stays Python's own.
    """
    #  void QQmlQmldirData::dataReceived(const SourceCodeData &a0)
    ritual = (
        'ritual_ZN14QQmlQmldirData12dataReceivedERKN12QQmlDataBlob14SourceC'
        'odeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQmlQmldirData12dataReceivedERKN12QQmlDataBlob14S'
          'ourceCodeDataE')
    self.uglySide.call(ritual, self._valueOf(data))

  @overload(WAIT['QQmlPrivate.CachedQmlUnit'])
  @overload(NoneType)
  def initializeFromCachedUnit(
      self,
      a0: Optional[QQmlPrivate.CachedQmlUnit],
  ) -> None:
    """
    Calls Qt's 'void QQmlQmldirData::initializeFromCachedUnit(const
    QQmlPrivate::CachedQmlUnit *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlqmldirdata.html#initializeFromCachedUnit

    Parameters
    ----------

    a0 : Optional[QQmlPrivate.CachedQmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlQmldirData::initializeFromCachedUnit(const
    #      QQmlPrivate::CachedQmlUnit *a0)
    ritual = (
        'ritual_ZN14QQmlQmldirData24initializeFromCachedUnitEPKN11QQmlPriva'
        'te13CachedQmlUnitE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQmlQmldirData24initializeFromCachedUnitEPKN11QQm'
          'lPrivate13CachedQmlUnitE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @staticmethod
  def processImports(*__, **_) -> Never:
    """
    Qt's 'QQmlQmldirData::processImports': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlQmldirData.processImports' has no cute function yet. Qt's "
        "'QQmlQmldirData::processImports': a template: a pattern and no "
        "single function.")

  @staticmethod
  def setPriority(*__, **_) -> Never:
    """
    Qt's 'void QQmlQmldirData::setPriority(Blob *a0, const PendingImportPtr
    &a1, int a2)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlQmldirData.setPriority' has no cute function yet. Qt's 'void "
        "QQmlQmldirData::setPriority(Blob *a0, const PendingImportPtr &a1, "
        "int a2)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which "
        "has no cute class yet.")
