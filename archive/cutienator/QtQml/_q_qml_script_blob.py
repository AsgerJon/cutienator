"""
QQmlScriptBlob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlscriptblob_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlScriptBlob to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
from . import QQmlDataBlob, QQmlNotifyingBlob, QQmlPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from . import QQmlTypeLoader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlTypeLoader = WAIT['QQmlTypeLoader']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlScriptBlob(QQmlNotifyingBlob):
  """
  The cute side of Qt's QQmlScriptBlob: a plain Python object standing in
  front of one C++ QQmlScriptBlob.

  It is built on the cute 'QQmlNotifyingBlob', as Qt's QQmlScriptBlob is
  built on Qt's QQmlNotifyingBlob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlScriptBlob that has a ritual and that Python can
  call so far, 4 names in all: 'dataReceived', 'initializeFromCachedUnit',
  'done', 'stringAt'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlScriptBlob that Python can read are
  attributes, 2 in all: 'm_scripts', 'm_isModule'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlScriptBlob::~QQmlScriptBlob()': the destructor: Python never
    removes a C++ QQmlScriptBlob.
  - Qt's 'QQmlRefPointer<QQmlScriptData> QQmlScriptBlob::scriptData() const':
    gives a type Python has no way to take yet.
  - Qt's 'void QQmlScriptBlob::scriptImported(const
    QQmlRefPointer<QQmlScriptBlob> &blob, const QV4::CompiledData::Location
    &location, const QString &qualifier, const QString &nameSpace)': names
    'QQmlRefPointer<QQmlScriptBlob>', which has no cute class yet.
  - Qt's 'void
    QQmlScriptBlob::initializeFromCompilationUnit(QQmlRefPointer<QV4::
    CompiledData::CompilationUnit> &&cu)': takes a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlScriptBlob is created at the first use, not by
    'QQmlScriptBlob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlScriptBlob.
  - Each name of Qt's QQmlScriptBlob that has no cute function yet,
    'initializeFromCompilationUnit', 'scriptData', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlScriptBlob, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class IsESModule(CuteNum, scoped=True):
    """
    The enum 'QQmlScriptBlob::IsESModule' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  #  The classes Qt writes inside QQmlScriptBlob, each a class in here as in
  #  C++.

  class ScriptReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlScriptBlob::ScriptReference: a plain Python
    object standing in front of one C++ QQmlScriptBlob::ScriptReference.

    C++ hands a QQmlScriptBlob::ScriptReference around as a copy, so every
    C++ QQmlScriptBlob::ScriptReference behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlScriptBlob::ScriptReference yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlScriptBlob::ScriptReference that Python can read are attributes, 3 in
    all: 'location', 'qualifier', 'nameSpace'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlScriptBlob::ScriptReference::~ScriptReference()': the
      destructor: Python removes its C++ QQmlScriptBlob::ScriptReference by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlScriptBlob::ScriptReference is created at the first use,
      not by 'QQmlScriptBlob::ScriptReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlScriptBlob::ScriptReference back gives a copy
      the ritual made for Python, in a new cute
      QQmlScriptBlob::ScriptReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlScriptBlob::ScriptReference'

    #  Qt's '~QQmlScriptBlob::ScriptReference()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlScriptBlob::ScriptReference
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQmlScriptBlob15ScriptReferenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlScriptBlob::ScriptReference, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    location = Field()
    qualifier = Field()
    nameSpace = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @location.GET
    def _getLocation(self) -> QV4.CompiledData.Location:
      """
      Reads Qt's data member 'QV4::CompiledData::Location
      QQmlScriptBlob::ScriptReference::location' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlScriptBlob::ScriptReference. It keeps this object alive while it is
      held.
      """
      #  reads the data member QV4::CompiledData::Location
      #      QQmlScriptBlob::ScriptReference::location
      address = self.uglySide.call(
          'ritual_get_14QQmlScriptBlob15ScriptReference8location',
      )
      return QV4.CompiledData.Location._cuteInside(address, self)

    @qualifier.GET
    def _getQualifier(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlScriptBlob::ScriptReference::qualifier'.
      """
      #  reads the data member QString
      #      QQmlScriptBlob::ScriptReference::qualifier
      return self.uglySide.call(
          'ritual_get_14QQmlScriptBlob15ScriptReference9qualifier',
      )

    @nameSpace.GET
    def _getNameSpace(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlScriptBlob::ScriptReference::nameSpace'.
      """
      #  reads the data member QString
      #      QQmlScriptBlob::ScriptReference::nameSpace
      return self.uglySide.call(
          'ritual_get_14QQmlScriptBlob15ScriptReference9nameSpace',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @location.SET
    def _setLocation(self, value: QV4.CompiledData.Location) -> None:
      """
      Writes Qt's data member 'QV4::CompiledData::Location
      QQmlScriptBlob::ScriptReference::location'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.CompiledData.Location):
        raise TypeException('location', value, QV4.CompiledData.Location)
      #  writes the data member QV4::CompiledData::Location
      #      QQmlScriptBlob::ScriptReference::location
      self.uglySide.call(
          'ritual_set_14QQmlScriptBlob15ScriptReference8location',
          self._valueOf(value),
      )

    @qualifier.SET
    def _setQualifier(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlScriptBlob::ScriptReference::qualifier'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('qualifier', value, str)
      #  writes the data member QString
      #      QQmlScriptBlob::ScriptReference::qualifier
      self.uglySide.call(
          'ritual_set_14QQmlScriptBlob15ScriptReference9qualifier', value,
      )

    @nameSpace.SET
    def _setNameSpace(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlScriptBlob::ScriptReference::nameSpace'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('nameSpace', value, str)
      #  writes the data member QString
      #      QQmlScriptBlob::ScriptReference::nameSpace
      self.uglySide.call(
          'ritual_set_14QQmlScriptBlob15ScriptReference9nameSpace', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScriptReference:
      """
      Gives a new QQmlScriptBlob::ScriptReference made by Qt's copy
      constructor: a C++ QQmlScriptBlob::ScriptReference of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlScriptBlob.ScriptReference(self)

    def __deepcopy__(self, memo: dict) -> ScriptReference:
      """As '__copy__': C++ copies a QQmlScriptBlob::ScriptReference whole."""
      return QQmlScriptBlob.ScriptReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlScriptBlob::ScriptReference::ScriptReference()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlscriptblob-scriptreference.html
      """
      #  QQmlScriptBlob::ScriptReference::ScriptReference()
      self._noteCreation(
          QQmlScriptBlob.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN14QQmlScriptBlob15ScriptReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlScriptBlob.ScriptReference) -> None:
      """
      Notes what was given, for Qt's
      'QQmlScriptBlob::ScriptReference::ScriptReference(const
      QQmlScriptBlob::ScriptReference &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlscriptblob-scriptreference.html

      Parameters
      ----------

      other : QQmlScriptBlob.ScriptReference
        Passed on as a value: Qt reads the C++
        QQmlScriptBlob::ScriptReference, which stays Python's own.
      """
      #  QQmlScriptBlob::ScriptReference::ScriptReference(const
      #      QQmlScriptBlob::ScriptReference &other)
      self._noteCreation(
          QQmlScriptBlob.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN14QQmlScriptBlob15ScriptReferenceC1ERKS0_',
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

  #  Qt's 'QList<QQmlScriptBlob::ScriptReference>': the list of
  #  QQmlScriptBlob::ScriptReference, which 'QList[ScriptReference]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QQmlScriptBlob::ScriptReference.
  QList.createSpecialization(
      ScriptReference, 'value',
      make='ritual_list_make_QQmlScriptBlob__ScriptReference',
      add='ritual_list_add_QQmlScriptBlob__ScriptReference',
      size='ritual_list_size_QQmlScriptBlob__ScriptReference',
      at='ritual_list_at_QQmlScriptBlob__ScriptReference',
      drop='ritual_list_drop_QQmlScriptBlob__ScriptReference',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlScriptBlob'

  #  A C++ QQmlScriptBlob Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlScriptBlob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlScriptBlob, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_scripts = Field()
  m_isModule = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scripts.GET
  def _getM_scripts(self) -> QList[ScriptReference]:
    """
    Reads Qt's data member 'QList<QQmlScriptBlob::ScriptReference>
    QQmlScriptBlob::m_scripts' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlScriptBlob. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<ScriptReference> QQmlScriptBlob::m_scripts
    address = self.uglySide.call('ritual_get_14QQmlScriptBlob9m_scripts')
    return QList[QQmlScriptBlob.ScriptReference]._cuteInside(address, self)

  @m_isModule.GET
  def _getM_isModule(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlScriptBlob::m_isModule'.
    """
    #  reads the data member const bool QQmlScriptBlob::m_isModule
    return self.uglySide.call('ritual_get_14QQmlScriptBlob10m_isModule')

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QQmlScriptBlob::stringAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptblob.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlScriptBlob::stringAt(int index) const
    ritual = 'ritual_ZNK14QQmlScriptBlob8stringAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QQmlScriptBlob8stringAtEi'
    return self.uglySide.call(ritual, index)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scripts.SET
  def _setM_scripts(self, value: QList[ScriptReference]) -> None:
    """
    Writes Qt's data member 'QList<QQmlScriptBlob::ScriptReference>
    QQmlScriptBlob::m_scripts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlScriptBlob.ScriptReference](value)
    if not isinstance(value, QList[QQmlScriptBlob.ScriptReference]):
      raise TypeException(
          'm_scripts', value, QList[QQmlScriptBlob.ScriptReference])
    #  writes the data member QList<ScriptReference>
    #      QQmlScriptBlob::m_scripts
    self.uglySide.call(
        'ritual_set_14QQmlScriptBlob9m_scripts', self._valueOf(value),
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

  @overload(QUrl, QQmlTypeLoader, IsESModule)
  @overload(QUrl, NoneType, IsESModule)
  def __init__(
      self,
      url: QUrl,
      typeLoader: Optional[QQmlTypeLoader],
      isESModule: IsESModule,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlScriptBlob::QQmlScriptBlob(const QUrl
    &url, QQmlTypeLoader *typeLoader, IsESModule isESModule)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptblob.html#QQmlScriptBlob

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isESModule : IsESModule
      Passed on as its number.
    """
    #  QQmlScriptBlob::QQmlScriptBlob(const QUrl &url, QQmlTypeLoader
    #      *typeLoader, IsESModule isESModule)
    self._noteCreation(QQmlScriptBlob, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN14QQmlScriptBlobC1ERK4QUrlP14QQmlTypeLoaderNS_10IsESModul'
        'eE',
        self._valueOf(url), self._addressOf(typeLoader), isESModule.value,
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
    Calls Qt's 'void QQmlScriptBlob::dataReceived(const SourceCodeData &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptblob.html#dataReceived

    Parameters
    ----------

    data : QQmlDataBlob.SourceCodeData
      Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
      which stays Python's own.
    """
    #  void QQmlScriptBlob::dataReceived(const SourceCodeData &a0)
    ritual = (
        'ritual_ZN14QQmlScriptBlob12dataReceivedERKN12QQmlDataBlob14SourceC'
        'odeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQmlScriptBlob12dataReceivedERKN12QQmlDataBlob14S'
          'ourceCodeDataE')
    self.uglySide.call(ritual, self._valueOf(data))

  @overload(WAIT['QQmlPrivate.CachedQmlUnit'])
  @overload(NoneType)
  def initializeFromCachedUnit(
      self,
      unit: Optional[QQmlPrivate.CachedQmlUnit],
  ) -> None:
    """
    Calls Qt's 'void QQmlScriptBlob::initializeFromCachedUnit(const
    QQmlPrivate::CachedQmlUnit *unit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlscriptblob.html#initializeFromCachedUnit

    Parameters
    ----------

    unit : Optional[QQmlPrivate.CachedQmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlScriptBlob::initializeFromCachedUnit(const
    #      QQmlPrivate::CachedQmlUnit *unit)
    ritual = (
        'ritual_ZN14QQmlScriptBlob24initializeFromCachedUnitEPKN11QQmlPriva'
        'te13CachedQmlUnitE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QQmlScriptBlob24initializeFromCachedUnitEPKN11QQm'
          'lPrivate13CachedQmlUnitE')
    self.uglySide.call(ritual, self._addressOf(unit))

  def done(self) -> None:
    """
    Calls Qt's 'void QQmlScriptBlob::done()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlscriptblob.html#done
    """
    #  void QQmlScriptBlob::done()
    ritual = 'ritual_ZN14QQmlScriptBlob4doneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QQmlScriptBlob4doneEv'
    self.uglySide.call(ritual)

  @staticmethod
  def initializeFromCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlScriptBlob::initializeFromCompilationUnit(QQmlRefPointer<QV4::
    CompiledData::CompilationUnit> &&cu)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QQmlScriptBlob.initializeFromCompilationUnit' has no cute "
        "function yet. Qt's 'void "
        "QQmlScriptBlob::initializeFromCompilationUnit(QQmlRefPointer<QV4::C"
        "ompiledData::CompilationUnit> &&cu)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def scriptData(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlScriptData> QQmlScriptBlob::scriptData() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlScriptBlob.scriptData' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlScriptData> QQmlScriptBlob::scriptData() "
        "const': gives a type Python has no way to take yet.")
