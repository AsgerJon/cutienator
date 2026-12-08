"""
QQmlBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbinding_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlBinding to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlAbstractBinding, QQmlJavaScriptExpression, QQmlPropertyData
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QObject, QVariant
  from . import QQmlContext, QQmlProperty, QQmlScriptString
  from . import QQmlSourceLocation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']
  QQmlContext = WAIT['QQmlContext']
  QQmlProperty = WAIT['QQmlProperty']
  QQmlScriptString = WAIT['QQmlScriptString']
  QQmlSourceLocation = WAIT['QQmlSourceLocation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlBinding(QQmlJavaScriptExpression, QQmlAbstractBinding):
  """
  The cute side of Qt's QQmlBinding: a plain Python object standing in front
  of one C++ QQmlBinding.

  It is built on the cute 'QQmlJavaScriptExpression', as Qt's QQmlBinding is
  built on Qt's QQmlJavaScriptExpression, and has everything that class has.
  It is built on the cute 'QQmlAbstractBinding' as well, as Qt's QQmlBinding
  is built on Qt's QQmlAbstractBinding too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QQmlBinding that has a ritual and that Python can
  call so far, 21 names in all: 'create', 'kind',
  'mustCaptureBindableProperty', 'refresh', 'setEnabled', 'expression',
  'update', 'printBindingLoopError', 'evaluate', 'expressionChanged',
  'sourceLocation', 'setSourceLocation', 'setBoundFunction',
  'hasBoundFunction', 'dependencies', 'hasDependencies', 'doUpdate', 'write',
  'slowWrite', 'newBinding', 'handleWriteError'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQmlBinding that Python
  can read are attributes, 2 in all: 'm_sourceLocation', 'm_boundFunction';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlBinding *QQmlBinding::create(const QQmlPropertyData *a0, const
    QString &a1, QObject *a2, const QQmlRefPointer<QQmlContextData> &a3,
    const QString &url, quint16 lineNumber)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlBinding *QQmlBinding::create(const QQmlPropertyData *property,
    QV4::Function *function, QObject *obj, const
    QQmlRefPointer<QQmlContextData> &ctxt, QV4::ExecutionContext *scope)':
    names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlBinding *QQmlBinding::create(QMetaType propertyType,
    QV4::Function *function, QObject *obj, const
    QQmlRefPointer<QQmlContextData> &ctxt, QV4::ExecutionContext *scope)':
    names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlBinding *QQmlBinding::createTranslationBinding(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QV4::CompiledData::Binding *binding, QObject *obj, const
    QQmlRefPointer<QQmlContextData> &ctxt)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'QQmlBinding *QQmlBinding::createTranslationBinding(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
    QQmlRefPointer<QQmlContextData> &ctxt, const QString &propertyName, const
    QQmlTranslation &translationData, const QQmlSourceLocation &location,
    QObject *obj)': names 'QQmlRefPointer<QV4::ExecutableCompilationUnit>',
    which has no cute class yet.
  - Qt's 'QQmlBinding::~QQmlBinding()': the destructor: Python never removes
    a C++ QQmlBinding.
  - Qt's 'QV4::ReturnedValue QQmlBinding::evaluate(bool *isUndefined)': takes
    in Python what 'QVariant QQmlBinding::evaluate()' takes.

  What has no ritual
  ------------------

  1 of the 34 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQmlBinding is created at the first use, not by
    'QQmlBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlBinding.
  - Each name of Qt's QQmlBinding that has no cute function yet,
    'createTranslationBinding', 'getPropertyType', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  - A class of a program built on QQmlBinding writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlPropertyData, QQmlScriptString, QObject, QQmlContext)
  @overload(QQmlPropertyData, QQmlScriptString, QObject, NoneType)
  @overload(QQmlPropertyData, QQmlScriptString, NoneType, QQmlContext)
  @overload(QQmlPropertyData, QQmlScriptString, NoneType, NoneType)
  @overload(NoneType, QQmlScriptString, QObject, QQmlContext)
  @overload(NoneType, QQmlScriptString, QObject, NoneType)
  @overload(NoneType, QQmlScriptString, NoneType, QQmlContext)
  @overload(NoneType, QQmlScriptString, NoneType, NoneType)
  def create(
      property: Optional[QQmlPropertyData],
      script: QQmlScriptString,
      obj: Optional[QObject],
      ctxt: Optional[QQmlContext],
  ) -> Optional[QQmlBinding]:
    """
    Calls Qt's 'QQmlBinding *QQmlBinding::create(const QQmlPropertyData *a0,
    const QQmlScriptString &a1, QObject *a2, QQmlContext *a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#create

    Parameters
    ----------

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    script : QQmlScriptString
      Passed on as a value: Qt reads the C++ QQmlScriptString, which stays
      Python's own.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ctxt : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlBinding *QQmlBinding::create(const QQmlPropertyData *a0, const
    #      QQmlScriptString &a1, QObject *a2, QQmlContext *a3)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlBinding6createEPK16QQmlPropertyDataRK16QQmlScriptSt'
        'ringP7QObjectP11QQmlContext',
        CuteMixin._addressOf(property), CuteMixin._valueOf(script),
        CuteMixin._addressOf(obj, 'QObject'), CuteMixin._addressOf(ctxt),
    )
    return QQmlBinding._cuteAt(address)

  @staticmethod
  @overload(QQmlPropertyData)
  @overload(NoneType)
  def newBinding(
      property: Optional[QQmlPropertyData],
  ) -> Optional[QQmlBinding]:
    """
    Calls Qt's 'QQmlBinding *QQmlBinding::newBinding(const QQmlPropertyData
    *property)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#newBinding

    Parameters
    ----------

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlBinding *QQmlBinding::newBinding(const QQmlPropertyData *property)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlBinding10newBindingEPK16QQmlPropertyData',
        CuteMixin._addressOf(property),
    )
    return QQmlBinding._cuteAt(address)

  @staticmethod
  @overload(QMetaType)
  def newBinding(propertyType: QMetaType) -> Optional[QQmlBinding]:
    """
    Calls Qt's 'QQmlBinding *QQmlBinding::newBinding(QMetaType
    propertyType)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#newBinding

    Parameters
    ----------

    propertyType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[QQmlBinding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlBinding *QQmlBinding::newBinding(QMetaType propertyType)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlBinding10newBindingE9QMetaType',
        CuteMixin._valueOf(propertyType),
    )
    return QQmlBinding._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlBinding'

  #  Qt's QQmlBinding is built on more than one class. The part of a C++
  #  QQmlBinding that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlAbstractBinding': 'ritual_cast_QQmlBinding_QQmlAbstractBinding',
  }

  #  A C++ QQmlBinding Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlBinding'

  #  The functions Qt calls itself that QQmlBinding is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'hasDependencies': (
          ('_ZNK11QQmlBinding15hasDependenciesEv',
           ('bool', 'number', ''),
           ()),
      ),
      'doUpdate': (
          ('_ZN11QQmlBinding8doUpdateERKN24QQmlJavaScriptExpression13Delete'
           'WatcherE6QFlagsIN16QQmlPropertyData9WriteFlagEERN3QV45ScopeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtQml:QQmlJavaScriptExpression.DeleteWatcher'),
               ('int', 'flags', 'QtQml:QQmlPropertyData.WriteFlag'),
               ('address', 'address', 'QtQml:QV4.Scope'),
           )),
      ),
      'write': (
          ('_ZN11QQmlBinding5writeERKN3QV45ValueEb6QFlagsIN16QQmlPropertyDa'
           'ta9WriteFlagEE',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtQml:QV4.Value'),
               ('bool', 'number', ''),
               ('int', 'flags', 'QtQml:QQmlPropertyData.WriteFlag'),
           )),
          ('_ZN11QQmlBinding5writeEPv9QMetaTypeb6QFlagsIN16QQmlPropertyData'
           '9WriteFlagEE',
           ('bool', 'number', ''),
           (
               ('address', 'memory', ''),
               ('address', 'value', 'QtCore:QMetaType'),
               ('bool', 'number', ''),
               ('int', 'flags', 'QtQml:QQmlPropertyData.WriteFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlBinding, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_sourceLocation = Field()
  m_boundFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceLocation.GET
  def _getM_sourceLocation(self) -> Optional[QQmlSourceLocation]:
    """
    Reads Qt's data member 'QQmlSourceLocation *
    QQmlBinding::m_sourceLocation'.
    """
    #  reads the data member QQmlSourceLocation *
    #      QQmlBinding::m_sourceLocation
    address = self.uglySide.call(
        'ritual_get_11QQmlBinding16m_sourceLocation',
    )
    from . import QQmlSourceLocation
    return QQmlSourceLocation._cuteAt(address)

  @m_boundFunction.GET
  def _getM_boundFunction(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQmlBinding::m_boundFunction' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlBinding. It
    keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQmlBinding::m_boundFunction
    address = self.uglySide.call('ritual_get_11QQmlBinding15m_boundFunction')
    return QV4.PersistentValue._cuteInside(address, self)

  def kind(self) -> QQmlAbstractBinding.Kind:
    """
    Calls Qt's 'Kind QQmlBinding::kind() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#kind

    Returns
    -------

    QQmlAbstractBinding.Kind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlAbstractBinding.Kind(number)' gives.
    """
    #  Kind QQmlBinding::kind() const
    return QQmlAbstractBinding.Kind(self.uglySide.call(
        'ritual_ZNK11QQmlBinding4kindEv',
    ))

  def mustCaptureBindableProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::mustCaptureBindableProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlbinding.html#mustCaptureBindableProperty
    """
    #  bool QQmlBinding::mustCaptureBindableProperty() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlBinding27mustCaptureBindablePropertyEv',
    )

  def expression(self) -> str:
    """
    Calls Qt's 'QString QQmlBinding::expression() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#expression

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlBinding::expression() const
    ritual = 'ritual_ZNK11QQmlBinding10expressionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QQmlBinding10expressionEv'
    return self.uglySide.call(ritual)

  def sourceLocation(self) -> QQmlSourceLocation:
    """
    Calls Qt's 'QQmlSourceLocation QQmlBinding::sourceLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#sourceLocation

    Returns
    -------

    QQmlSourceLocation
      A new cute QQmlSourceLocation around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlSourceLocation QQmlBinding::sourceLocation() const
    ritual = 'ritual_ZNK11QQmlBinding14sourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QQmlBinding14sourceLocationEv'
    address = self.uglySide.call(ritual)
    from . import QQmlSourceLocation
    return QQmlSourceLocation._cuteOwning(address)

  def hasBoundFunction(self) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::hasBoundFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#hasBoundFunction
    """
    #  bool QQmlBinding::hasBoundFunction() const
    return self.uglySide.call('ritual_ZNK11QQmlBinding16hasBoundFunctionEv')

  def dependencies(self) -> QList[QQmlProperty]:
    """
    Calls Qt's 'QList<QQmlProperty> QQmlBinding::dependencies() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#dependencies

    Returns
    -------

    QList[QQmlProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlProperty> QQmlBinding::dependencies() const
    address = self.uglySide.call('ritual_ZNK11QQmlBinding12dependenciesEv')
    from . import QQmlProperty
    return QList[QQmlProperty]._cuteOwning(address)

  def hasDependencies(self) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::hasDependencies() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#hasDependencies
    """
    #  bool QQmlBinding::hasDependencies() const
    ritual = 'ritual_ZNK11QQmlBinding15hasDependenciesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QQmlBinding15hasDependenciesEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceLocation.SET
  def _setM_sourceLocation(self, value: QQmlSourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlSourceLocation *
    QQmlBinding::m_sourceLocation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlSourceLocation
    if not isinstance(value, (QQmlSourceLocation, NoneType)):
      raise TypeException(
          'm_sourceLocation', value, QQmlSourceLocation, NoneType)
    #  writes the data member QQmlSourceLocation *
    #      QQmlBinding::m_sourceLocation
    self.uglySide.call(
        'ritual_set_11QQmlBinding16m_sourceLocation', self._addressOf(value),
    )

  @m_boundFunction.SET
  def _setM_boundFunction(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQmlBinding::m_boundFunction'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('m_boundFunction', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQmlBinding::m_boundFunction
    self.uglySide.call(
        'ritual_set_11QQmlBinding15m_boundFunction', self._valueOf(value),
    )

  @overload(bool)
  @overload(bool, QQmlPropertyData.WriteFlags)
  def setEnabled(
      self,
      e: bool,
      flags: QQmlPropertyData.WriteFlags = (
          QQmlPropertyData.WriteFlags.DontRemoveBinding),
  ) -> None:
    """
    Calls Qt's 'void QQmlBinding::setEnabled(bool a0,
    QQmlPropertyData::WriteFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#setEnabled

    Parameters
    ----------

    e : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlPropertyData.WriteFlags.DontRemoveBinding.
    """
    #  void QQmlBinding::setEnabled(bool a0, QQmlPropertyData::WriteFlags
    #      flags)
    ritual = (
        'ritual_ZN11QQmlBinding10setEnabledEb6QFlagsIN16QQmlPropertyData9Wr'
        'iteFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QQmlBinding10setEnabledEb6QFlagsIN16QQmlPropertyD'
          'ata9WriteFlagEE')
    self.uglySide.call(ritual, e, flags.value)

  @overload(QQmlSourceLocation)
  def setSourceLocation(self, location: QQmlSourceLocation) -> None:
    """
    Calls Qt's 'void QQmlBinding::setSourceLocation(const QQmlSourceLocation
    &location)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#setSourceLocation

    Parameters
    ----------

    location : QQmlSourceLocation
      Passed on as a value: Qt reads the C++ QQmlSourceLocation, which stays
      Python's own.
    """
    #  void QQmlBinding::setSourceLocation(const QQmlSourceLocation
    #      &location)
    self.uglySide.call(
        'ritual_ZN11QQmlBinding17setSourceLocationERK18QQmlSourceLocation',
        self._valueOf(location),
    )

  @overload(WAIT['QV4.BoundFunction'])
  @overload(NoneType)
  def setBoundFunction(
      self,
      boundFunction: Optional[QV4.BoundFunction],
  ) -> None:
    """
    Calls Qt's 'void QQmlBinding::setBoundFunction(QV4::BoundFunction
    *boundFunction)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#setBoundFunction

    Parameters
    ----------

    boundFunction : Optional[QV4.BoundFunction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlBinding::setBoundFunction(QV4::BoundFunction *boundFunction)
    self.uglySide.call(
        'ritual_ZN11QQmlBinding16setBoundFunctionEPN3QV413BoundFunctionE',
        self._addressOf(boundFunction),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlBinding::QQmlBinding()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#QQmlBinding
    """
    #  QQmlBinding::QQmlBinding()
    self._noteCreation(QQmlBinding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlBindingC1Ev',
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

  def refresh(self) -> None:
    """
    Calls Qt's 'void QQmlBinding::refresh()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#refresh
    """
    #  void QQmlBinding::refresh()
    ritual = 'ritual_ZN11QQmlBinding7refreshEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QQmlBinding7refreshEv'
    self.uglySide.call(ritual)

  @overload()
  @overload(QQmlPropertyData.WriteFlags)
  def update(
      self,
      flags: QQmlPropertyData.WriteFlags = (
          QQmlPropertyData.WriteFlags.DontRemoveBinding),
  ) -> None:
    """
    Calls Qt's 'void QQmlBinding::update(QQmlPropertyData::WriteFlags
    flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#update

    Parameters
    ----------

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlPropertyData.WriteFlags.DontRemoveBinding.
    """
    #  void QQmlBinding::update(QQmlPropertyData::WriteFlags flags)
    self.uglySide.call(
        'ritual_ZN11QQmlBinding6updateE6QFlagsIN16QQmlPropertyData9WriteFla'
        'gEE',
        flags.value,
    )

  @overload(QQmlProperty)
  def printBindingLoopError(self, prop: QQmlProperty) -> None:
    """
    Calls Qt's 'void QQmlBinding::printBindingLoopError(const QQmlProperty
    &prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlbinding.html#printBindingLoopError

    Parameters
    ----------

    prop : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.
    """
    #  void QQmlBinding::printBindingLoopError(const QQmlProperty &prop)
    ritual = 'ritual_ZN11QQmlBinding21printBindingLoopErrorERK12QQmlProperty'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QQmlBinding21printBindingLoopErrorERK12QQmlProper'
          'ty')
    self.uglySide.call(ritual, self._valueOf(prop))

  @overload()
  def evaluate(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlBinding::evaluate()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#evaluate

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlBinding::evaluate()
    address = self.uglySide.call('ritual_ZN11QQmlBinding8evaluateEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(object, QMetaType)
  def evaluate(self, result: object, type: QMetaType) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::evaluate(void *result, QMetaType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#evaluate

    Parameters
    ----------

    result : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QQmlBinding::evaluate(void *result, QMetaType type)
    result = self._memoryOf(result, None, True)
    return self.uglySide.call(
        'ritual_ZN11QQmlBinding8evaluateEPv9QMetaType',
        result[0], self._valueOf(type),
    )

  def expressionChanged(self) -> None:
    """
    Calls Qt's 'void QQmlBinding::expressionChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#expressionChanged
    """
    #  void QQmlBinding::expressionChanged()
    ritual = 'ritual_ZN11QQmlBinding17expressionChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QQmlBinding17expressionChangedEv'
    self.uglySide.call(ritual)

  @overload(
      QQmlJavaScriptExpression.DeleteWatcher, QQmlPropertyData.WriteFlags,
      WAIT['QV4.Scope'],
  )
  def doUpdate(
      self,
      watcher: QQmlJavaScriptExpression.DeleteWatcher,
      flags: QQmlPropertyData.WriteFlags,
      scope: QV4.Scope,
  ) -> None:
    """
    Calls Qt's 'void QQmlBinding::doUpdate(const DeleteWatcher &watcher,
    QQmlPropertyData::WriteFlags flags, QV4::Scope &scope)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#doUpdate

    Parameters
    ----------

    watcher : QQmlJavaScriptExpression.DeleteWatcher
      Passed on as a value: Qt reads the C++
      QQmlJavaScriptExpression::DeleteWatcher, which stays Python's own.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlBinding::doUpdate(const DeleteWatcher &watcher,
    #      QQmlPropertyData::WriteFlags flags, QV4::Scope &scope)
    ritual = (
        'ritual_ZN11QQmlBinding8doUpdateERKN24QQmlJavaScriptExpression13Del'
        'eteWatcherE6QFlagsIN16QQmlPropertyData9WriteFlagEERN3QV45ScopeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QQmlBinding8doUpdateERKN24QQmlJavaScriptExpressio'
          'n13DeleteWatcherE6QFlagsIN16QQmlPropertyData9WriteFlagEERN3QV45S'
          'copeE')
    self.uglySide.call(
        ritual, self._valueOf(watcher), flags.value, self._addressOf(scope),
    )

  @overload(WAIT['QV4.Value'], bool, QQmlPropertyData.WriteFlags)
  @abstract
  def write(
      self,
      result: QV4.Value,
      isUndefined: bool,
      flags: QQmlPropertyData.WriteFlags,
  ) -> bool:
    """
    Qt's 'bool QQmlBinding::write(const QV4::Value &result, bool isUndefined,
    QQmlPropertyData::WriteFlags flags)', an abstract method: a class built
    on QQmlBinding writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#write

    Parameters
    ----------

    result : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    isUndefined : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.
    """

  @overload(object, object, bool, QQmlPropertyData.WriteFlags)
  @abstract
  def write(
      self,
      result: Optional[int],
      type: QMetaType,
      isUndefined: bool,
      flags: QQmlPropertyData.WriteFlags,
  ) -> bool:
    """
    Qt's 'bool QQmlBinding::write(void *result, QMetaType type, bool
    isUndefined, QQmlPropertyData::WriteFlags flags)', an abstract method: a
    class built on QQmlBinding writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#write

    Parameters
    ----------

    result : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    isUndefined : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.
    """

  @overload(
      QQmlPropertyData, QQmlPropertyData, WAIT['QV4.Value'], bool,
      QQmlPropertyData.WriteFlags,
  )
  def slowWrite(
      self,
      core: QQmlPropertyData,
      valueTypeData: QQmlPropertyData,
      result: QV4.Value,
      isUndefined: bool,
      flags: QQmlPropertyData.WriteFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::slowWrite(const QQmlPropertyData &core,
    const QQmlPropertyData &valueTypeData, const QV4::Value &result, bool
    isUndefined, QQmlPropertyData::WriteFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#slowWrite

    Parameters
    ----------

    core : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.

    valueTypeData : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.

    result : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    isUndefined : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.
    """
    #  bool QQmlBinding::slowWrite(const QQmlPropertyData &core, const
    #      QQmlPropertyData &valueTypeData, const QV4::Value &result, bool
    #      isUndefined, QQmlPropertyData::WriteFlags flags)
    return self.uglySide.call(
        'ritual_ZN11QQmlBinding9slowWriteERK16QQmlPropertyDataS2_RKN3QV45Va'
        'lueEb6QFlagsINS0_9WriteFlagEE',
        self._valueOf(core), self._valueOf(valueTypeData),
        self._valueOf(result), isUndefined, flags.value,
    )

  @overload(
      QQmlPropertyData, QQmlPropertyData, object, QMetaType, bool,
      QQmlPropertyData.WriteFlags,
  )
  def slowWrite(
      self,
      core: QQmlPropertyData,
      valueTypeData: QQmlPropertyData,
      result: object,
      resultType: QMetaType,
      isUndefined: bool,
      flags: QQmlPropertyData.WriteFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlBinding::slowWrite(const QQmlPropertyData &core,
    const QQmlPropertyData &valueTypeData, const void *result, QMetaType
    resultType, bool isUndefined, QQmlPropertyData::WriteFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#slowWrite

    Parameters
    ----------

    core : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.

    valueTypeData : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.

    result : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    resultType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    isUndefined : bool
      Passed on as it is.

    flags : QQmlPropertyData.WriteFlags
      Passed on as its number.
    """
    #  bool QQmlBinding::slowWrite(const QQmlPropertyData &core, const
    #      QQmlPropertyData &valueTypeData, const void *result, QMetaType
    #      resultType, bool isUndefined, QQmlPropertyData::WriteFlags flags)
    result = self._memoryOf(result, None, False)
    return self.uglySide.call(
        'ritual_ZN11QQmlBinding9slowWriteERK16QQmlPropertyDataS2_PKv9QMetaT'
        'ypeb6QFlagsINS0_9WriteFlagEE',
        self._valueOf(core), self._valueOf(valueTypeData), result[0],
        self._valueOf(resultType), isUndefined, flags.value,
    )

  @overload(object, QMetaType, QMetaType)
  def handleWriteError(
      self,
      result: object,
      resultType: QMetaType,
      metaType: QMetaType,
  ) -> None:
    """
    Calls Qt's 'void QQmlBinding::handleWriteError(const void *result,
    QMetaType resultType, QMetaType metaType)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlbinding.html#handleWriteError

    Parameters
    ----------

    result : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    resultType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QQmlBinding::handleWriteError(const void *result, QMetaType
    #      resultType, QMetaType metaType)
    result = self._memoryOf(result, None, False)
    self.uglySide.call(
        'ritual_ZN11QQmlBinding16handleWriteErrorEPKv9QMetaTypeS2_',
        result[0], self._valueOf(resultType), self._valueOf(metaType),
    )

  @staticmethod
  def createTranslationBinding(*__, **_) -> Never:
    """
    - Qt's 'QQmlBinding *QQmlBinding::createTranslationBinding(const
      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
      QV4::CompiledData::Binding *binding, QObject *obj, const
      QQmlRefPointer<QQmlContextData> &ctxt)': names
      'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
      class yet.
    - Qt's 'QQmlBinding *QQmlBinding::createTranslationBinding(const
      QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const
      QQmlRefPointer<QQmlContextData> &ctxt, const QString &propertyName,
      const QQmlTranslation &translationData, const QQmlSourceLocation
      &location, QObject *obj)': names
      'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute
      class yet.
    """
    raise NotImplementedError(
        "'QQmlBinding.createTranslationBinding' has no cute function yet. "
        "Qt's 'QQmlBinding *QQmlBinding::createTranslationBinding(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const "
        "QV4::CompiledData::Binding *binding, QObject *obj, const "
        "QQmlRefPointer<QQmlContextData> &ctxt)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet. Qt's 'QQmlBinding "
        "*QQmlBinding::createTranslationBinding(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, const "
        "QQmlRefPointer<QQmlContextData> &ctxt, const QString "
        "&propertyName, const QQmlTranslation &translationData, const "
        "QQmlSourceLocation &location, QObject *obj)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def getPropertyType(*__, **_) -> Never:
    """
    Qt's 'int QQmlBinding::getPropertyType() const': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQmlBinding.getPropertyType' has no cute function yet. Qt's 'int "
        "QQmlBinding::getPropertyType() const': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
