"""
QQmlJSMetaMethod binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSMetaMethod to be private: it declares the class in a header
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
from ..QtCore import QHash, QList, QMultiHash, QStringList
from ..QtQml import QQmlJS
from . import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QQmlJSAnnotation, QQmlJSMetaParameter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSAnnotation = WAIT['QQmlJSAnnotation']
  QQmlJSMetaParameter = WAIT['QQmlJSMetaParameter']


class QQmlJSMetaMethod(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSMetaMethod: a plain Python object standing in
  front of one C++ QQmlJSMetaMethod.

  C++ hands a QQmlJSMetaMethod around as a copy, so every C++
  QQmlJSMetaMethod behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSMetaMethod that has a ritual and that Python
  can call so far, 38 names in all: 'methodName', 'setMethodName',
  'sourceLocation', 'setSourceLocation', 'returnValue', 'setReturnValue',
  'returnTypeName', 'setReturnTypeName', 'parameters', 'parameterNames',
  'setParameters', 'addParameter', 'methodType', 'setMethodType', 'access',
  'revision', 'setRevision', 'isCloned', 'setIsCloned', 'isConstructor',
  'setIsConstructor', 'isJavaScriptFunction', 'setIsJavaScriptFunction',
  'isImplicitQmlPropertyChangeSignal',
  'setIsImplicitQmlPropertyChangeSignal', 'isConst', 'setIsConst', 'isValid',
  'annotations', 'setAnnotations', 'setJsFunctionIndex', 'jsFunctionIndex',
  'setConstructorIndex', 'constructorIndex', 'setMethodIndex', 'methodIndex',
  'setOtherMethodIndex', 'otherMethodIndex'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QQmlJSMetaMethod that Python
  can read are attributes, 15 in all: 'm_name', 'm_sourceLocation',
  'm_returnType', 'm_parameters', 'm_annotations', 'm_methodType',
  'm_methodAccess', 'm_revision', 'm_relativeFunctionIndex',
  'm_otherFunctionIndex', 'm_isCloned', 'm_isConstructor',
  'm_isJavaScriptFunction', 'm_isImplicitQmlPropertyChangeSignal',
  'm_isConst'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSharedPointer<const QQmlJSScope> QQmlJSMetaMethod::returnType()
    const': gives a type Python has no way to take yet.
  - Qt's 'void QQmlJSMetaMethod::setReturnType(QWeakPointer<const
    QQmlJSScope> type)': takes a type Python has no way to hand over yet.
  - Qt's 'std::pair<QList<QQmlJSMetaParameter>::iterator,
    QList<QQmlJSMetaParameter>::iterator>
    QQmlJSMetaMethod::mutableParametersRange()': gives a type Python has no
    way to take yet.
  - Qt's 'QQmlJSMetaMethod::~QQmlJSMetaMethod()': the destructor: Python
    removes its C++ QQmlJSMetaMethod by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 47 functions Qt declares: 2 leans on 'operator==(QQmlJSAnnotation
  const&, QQmlJSAnnotation const&)', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQmlJSMetaMethod is created at the first use, not by
    'QQmlJSMetaMethod(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSMetaMethod back gives a copy the ritual made
    for Python, in a new cute QQmlJSMetaMethod.
  - Each name of Qt's QQmlJSMetaMethod that has no cute function yet,
    'mutableParametersRange', 'returnType', 'setReturnType', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSMetaMethod, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AbsoluteFunctionIndex(CuteNum, scoped=True):
    """
    The enum 'QQmlJSMetaMethod::AbsoluteFunctionIndex' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Invalid = Kee[int](-1)

  class Access(CuteNum):
    """
    The enum 'QQmlJSMetaMethod::Access' of Qt, with the 3 names Qt gives in
    it.
    """

    Private = Kee[int](0)
    Protected = Kee[int](1)
    Public = Kee[int](2)

  class RelativeFunctionIndex(CuteNum, scoped=True):
    """
    The enum 'QQmlJSMetaMethod::RelativeFunctionIndex' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Invalid = Kee[int](-1)

  #  Qt's 'QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>': the list of
  #  QQmlJSMetaMethod::AbsoluteFunctionIndex, which
  #  'QList[AbsoluteFunctionIndex]' gives. It is made here, so that there is
  #  one as soon as there can be a QQmlJSMetaMethod::AbsoluteFunctionIndex.
  QList.createSpecialization(
      AbsoluteFunctionIndex, 'enum',
      make='ritual_list_make_QQmlJSMetaMethod__AbsoluteFunctionIndex',
      add='ritual_list_add_QQmlJSMetaMethod__AbsoluteFunctionIndex',
      size='ritual_list_size_QQmlJSMetaMethod__AbsoluteFunctionIndex',
      at='ritual_list_at_QQmlJSMetaMethod__AbsoluteFunctionIndex',
      drop='ritual_list_drop_QQmlJSMetaMethod__AbsoluteFunctionIndex',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSMetaMethod'

  #  Qt's '~QQmlJSMetaMethod()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSMetaMethod behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQmlJSMetaMethodD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSMetaMethod, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_name = Field()
  m_sourceLocation = Field()
  m_returnType = Field()
  m_parameters = Field()
  m_annotations = Field()
  m_methodType = Field()
  m_methodAccess = Field()
  m_revision = Field()
  m_relativeFunctionIndex = Field()
  m_otherFunctionIndex = Field()
  m_isCloned = Field()
  m_isConstructor = Field()
  m_isJavaScriptFunction = Field()
  m_isImplicitQmlPropertyChangeSignal = Field()
  m_isConst = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSMetaMethod::m_name'.
    """
    #  reads the data member QString QQmlJSMetaMethod::m_name
    return self.uglySide.call('ritual_get_16QQmlJSMetaMethod6m_name')

  @m_sourceLocation.GET
  def _getM_sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSMetaMethod::m_sourceLocation' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJSMetaMethod. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSMetaMethod::m_sourceLocation
    address = self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod16m_sourceLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_returnType.GET
  def _getM_returnType(self) -> QQmlJSMetaParameter:
    """
    Reads Qt's data member 'QQmlJSMetaReturnType
    QQmlJSMetaMethod::m_returnType' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSMetaMethod. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJSMetaReturnType
    #      QQmlJSMetaMethod::m_returnType
    address = self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod12m_returnType',
    )
    from . import QQmlJSMetaParameter
    return QQmlJSMetaParameter._cuteInside(address, self)

  @m_parameters.GET
  def _getM_parameters(self) -> QList[QQmlJSMetaParameter]:
    """
    Reads Qt's data member 'QList<QQmlJSMetaParameter>
    QQmlJSMetaMethod::m_parameters' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSMetaMethod. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSMetaParameter>
    #      QQmlJSMetaMethod::m_parameters
    address = self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod12m_parameters',
    )
    from . import QQmlJSMetaParameter
    return QList[QQmlJSMetaParameter]._cuteInside(address, self)

  @m_annotations.GET
  def _getM_annotations(self) -> QList[QQmlJSAnnotation]:
    """
    Reads Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSMetaMethod::m_annotations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSMetaMethod. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSAnnotation>
    #      QQmlJSMetaMethod::m_annotations
    address = self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod13m_annotations',
    )
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteInside(address, self)

  @m_methodType.GET
  def _getM_methodType(self) -> QQmlSA.MethodType:
    """
    Reads Qt's data member 'QQmlJSMetaMethod::MethodType
    QQmlJSMetaMethod::m_methodType'.
    """
    #  reads the data member MethodType QQmlJSMetaMethod::m_methodType
    return QQmlSA.MethodType(self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod12m_methodType',
    ))

  @m_methodAccess.GET
  def _getM_methodAccess(self) -> Access:
    """
    Reads Qt's data member 'QQmlJSMetaMethod::Access
    QQmlJSMetaMethod::m_methodAccess'.
    """
    #  reads the data member Access QQmlJSMetaMethod::m_methodAccess
    return QQmlJSMetaMethod.Access(self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod14m_methodAccess',
    ))

  @m_revision.GET
  def _getM_revision(self) -> int:
    """
    Reads Qt's data member 'int QQmlJSMetaMethod::m_revision'.
    """
    #  reads the data member int QQmlJSMetaMethod::m_revision
    return self.uglySide.call('ritual_get_16QQmlJSMetaMethod10m_revision')

  @m_relativeFunctionIndex.GET
  def _getM_relativeFunctionIndex(self) -> RelativeFunctionIndex:
    """
    Reads Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSMetaMethod::m_relativeFunctionIndex'.
    """
    #  reads the data member RelativeFunctionIndex
    #      QQmlJSMetaMethod::m_relativeFunctionIndex
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod23m_relativeFunctionIndex',
    ))

  @m_otherFunctionIndex.GET
  def _getM_otherFunctionIndex(self) -> RelativeFunctionIndex:
    """
    Reads Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSMetaMethod::m_otherFunctionIndex'.
    """
    #  reads the data member RelativeFunctionIndex
    #      QQmlJSMetaMethod::m_otherFunctionIndex
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod20m_otherFunctionIndex',
    ))

  @m_isCloned.GET
  def _getM_isCloned(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaMethod::m_isCloned'.
    """
    #  reads the data member bool QQmlJSMetaMethod::m_isCloned
    return self.uglySide.call('ritual_get_16QQmlJSMetaMethod10m_isCloned')

  @m_isConstructor.GET
  def _getM_isConstructor(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaMethod::m_isConstructor'.
    """
    #  reads the data member bool QQmlJSMetaMethod::m_isConstructor
    return self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod15m_isConstructor',
    )

  @m_isJavaScriptFunction.GET
  def _getM_isJavaScriptFunction(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaMethod::m_isJavaScriptFunction'.
    """
    #  reads the data member bool QQmlJSMetaMethod::m_isJavaScriptFunction
    return self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod22m_isJavaScriptFunction',
    )

  @m_isImplicitQmlPropertyChangeSignal.GET
  def _getM_isImplicitQmlPropertyChangeSignal(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal'.
    """
    #  reads the data member bool
    #      QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal
    return self.uglySide.call(
        'ritual_get_16QQmlJSMetaMethod35m_isImplicitQmlPropertyChangeSignal',
    )

  @m_isConst.GET
  def _getM_isConst(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaMethod::m_isConst'.
    """
    #  reads the data member bool QQmlJSMetaMethod::m_isConst
    return self.uglySide.call('ritual_get_16QQmlJSMetaMethod9m_isConst')

  def methodName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaMethod::methodName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#methodName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaMethod::methodName() const
    return self.uglySide.call('ritual_ZNK16QQmlJSMetaMethod10methodNameEv')

  def sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation QQmlJSMetaMethod::sourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#sourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSMetaMethod::sourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod14sourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def returnValue(self) -> QQmlJSMetaParameter:
    """
    Calls Qt's 'QQmlJSMetaReturnType QQmlJSMetaMethod::returnValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#returnValue

    Returns
    -------

    QQmlJSMetaParameter
      A new cute QQmlJSMetaParameter around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJSMetaReturnType QQmlJSMetaMethod::returnValue() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod11returnValueEv',
    )
    from . import QQmlJSMetaParameter
    return QQmlJSMetaParameter._cuteOwning(address)

  def returnTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaMethod::returnTypeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#returnTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaMethod::returnTypeName() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod14returnTypeNameEv',
    )

  def parameters(self) -> QList[QQmlJSMetaParameter]:
    """
    Calls Qt's 'QList<QQmlJSMetaParameter> QQmlJSMetaMethod::parameters()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#parameters

    Returns
    -------

    QList[QQmlJSMetaParameter]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaParameter> QQmlJSMetaMethod::parameters() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod10parametersEv',
    )
    from . import QQmlJSMetaParameter
    return QList[QQmlJSMetaParameter]._cuteOwning(address)

  def parameterNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSMetaMethod::parameterNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#parameterNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSMetaMethod::parameterNames() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod14parameterNamesEv',
    )
    return QStringList._cuteOwning(address)

  def methodType(self) -> QQmlSA.MethodType:
    """
    Calls Qt's 'QQmlJSMetaMethodType QQmlJSMetaMethod::methodType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#methodType

    Returns
    -------

    QQmlSA.MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.MethodType(number)' gives.
    """
    #  QQmlJSMetaMethodType QQmlJSMetaMethod::methodType() const
    return QQmlSA.MethodType(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod10methodTypeEv',
    ))

  def access(self) -> Access:
    """
    Calls Qt's 'Access QQmlJSMetaMethod::access() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#access

    Returns
    -------

    Access
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Access(number)' gives.
    """
    #  Access QQmlJSMetaMethod::access() const
    return QQmlJSMetaMethod.Access(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod6accessEv',
    ))

  def revision(self) -> int:
    """
    Calls Qt's 'int QQmlJSMetaMethod::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#revision
    """
    #  int QQmlJSMetaMethod::revision() const
    return self.uglySide.call('ritual_ZNK16QQmlJSMetaMethod8revisionEv')

  def isCloned(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isCloned() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#isCloned
    """
    #  bool QQmlJSMetaMethod::isCloned() const
    return self.uglySide.call('ritual_ZNK16QQmlJSMetaMethod8isClonedEv')

  def isConstructor(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isConstructor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#isConstructor
    """
    #  bool QQmlJSMetaMethod::isConstructor() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod13isConstructorEv',
    )

  def isJavaScriptFunction(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isJavaScriptFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#isJavaScriptFunction
    """
    #  bool QQmlJSMetaMethod::isJavaScriptFunction() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod20isJavaScriptFunctionEv',
    )

  def isImplicitQmlPropertyChangeSignal(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isImplicitQmlPropertyChangeSignal()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html
    """
    #  bool QQmlJSMetaMethod::isImplicitQmlPropertyChangeSignal() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod33isImplicitQmlPropertyChangeSignalEv',
    )

  def isConst(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isConst() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#isConst
    """
    #  bool QQmlJSMetaMethod::isConst() const
    return self.uglySide.call('ritual_ZNK16QQmlJSMetaMethod7isConstEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaMethod::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#isValid
    """
    #  bool QQmlJSMetaMethod::isValid() const
    return self.uglySide.call('ritual_ZNK16QQmlJSMetaMethod7isValidEv')

  def annotations(self) -> QList[QQmlJSAnnotation]:
    """
    Calls Qt's 'const QList<QQmlJSAnnotation>
    &QQmlJSMetaMethod::annotations() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#annotations

    Returns
    -------

    QList[QQmlJSAnnotation]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QQmlJSAnnotation> &QQmlJSMetaMethod::annotations() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod11annotationsEv',
    )
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteOwning(address)

  def jsFunctionIndex(self) -> RelativeFunctionIndex:
    """
    Calls Qt's 'RelativeFunctionIndex QQmlJSMetaMethod::jsFunctionIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#jsFunctionIndex

    Returns
    -------

    RelativeFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'RelativeFunctionIndex(number)' gives.
    """
    #  RelativeFunctionIndex QQmlJSMetaMethod::jsFunctionIndex() const
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod15jsFunctionIndexEv',
    ))

  def constructorIndex(self) -> RelativeFunctionIndex:
    """
    Calls Qt's 'RelativeFunctionIndex QQmlJSMetaMethod::constructorIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#constructorIndex

    Returns
    -------

    RelativeFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'RelativeFunctionIndex(number)' gives.
    """
    #  RelativeFunctionIndex QQmlJSMetaMethod::constructorIndex() const
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod16constructorIndexEv',
    ))

  def methodIndex(self) -> RelativeFunctionIndex:
    """
    Calls Qt's 'RelativeFunctionIndex QQmlJSMetaMethod::methodIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#methodIndex

    Returns
    -------

    RelativeFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'RelativeFunctionIndex(number)' gives.
    """
    #  RelativeFunctionIndex QQmlJSMetaMethod::methodIndex() const
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod11methodIndexEv',
    ))

  def otherMethodIndex(self) -> RelativeFunctionIndex:
    """
    Calls Qt's 'RelativeFunctionIndex QQmlJSMetaMethod::otherMethodIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#otherMethodIndex

    Returns
    -------

    RelativeFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'RelativeFunctionIndex(number)' gives.
    """
    #  RelativeFunctionIndex QQmlJSMetaMethod::otherMethodIndex() const
    return QQmlJSMetaMethod.RelativeFunctionIndex(self.uglySide.call(
        'ritual_ZNK16QQmlJSMetaMethod16otherMethodIndexEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSMetaMethod::m_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QQmlJSMetaMethod::m_name
    self.uglySide.call('ritual_set_16QQmlJSMetaMethod6m_name', value)

  @m_sourceLocation.SET
  def _setM_sourceLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSMetaMethod::m_sourceLocation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_sourceLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSMetaMethod::m_sourceLocation
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod16m_sourceLocation',
        self._valueOf(value),
    )

  @m_returnType.SET
  def _setM_returnType(self, value: QQmlJSMetaParameter) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaReturnType
    QQmlJSMetaMethod::m_returnType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSMetaParameter
    if not isinstance(value, QQmlJSMetaParameter):
      raise TypeException('m_returnType', value, QQmlJSMetaParameter)
    #  writes the data member QQmlJSMetaReturnType
    #      QQmlJSMetaMethod::m_returnType
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod12m_returnType', self._valueOf(value),
    )

  @m_parameters.SET
  def _setM_parameters(self, value: QList[QQmlJSMetaParameter]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSMetaParameter>
    QQmlJSMetaMethod::m_parameters'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSMetaParameter
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSMetaParameter](value)
    if not isinstance(value, QList[QQmlJSMetaParameter]):
      raise TypeException('m_parameters', value, QList[QQmlJSMetaParameter])
    #  writes the data member QList<QQmlJSMetaParameter>
    #      QQmlJSMetaMethod::m_parameters
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod12m_parameters', self._valueOf(value),
    )

  @m_annotations.SET
  def _setM_annotations(self, value: QList[QQmlJSAnnotation]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSMetaMethod::m_annotations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSAnnotation
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSAnnotation](value)
    if not isinstance(value, QList[QQmlJSAnnotation]):
      raise TypeException('m_annotations', value, QList[QQmlJSAnnotation])
    #  writes the data member QList<QQmlJSAnnotation>
    #      QQmlJSMetaMethod::m_annotations
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod13m_annotations', self._valueOf(value),
    )

  @m_methodType.SET
  def _setM_methodType(self, value: QQmlSA.MethodType) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaMethod::MethodType
    QQmlJSMetaMethod::m_methodType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlSA.MethodType):
      raise TypeException('m_methodType', value, QQmlSA.MethodType)
    #  writes the data member MethodType QQmlJSMetaMethod::m_methodType
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod12m_methodType', value.value,
    )

  @m_methodAccess.SET
  def _setM_methodAccess(self, value: Access) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaMethod::Access
    QQmlJSMetaMethod::m_methodAccess'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSMetaMethod.Access):
      raise TypeException('m_methodAccess', value, QQmlJSMetaMethod.Access)
    #  writes the data member Access QQmlJSMetaMethod::m_methodAccess
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod14m_methodAccess', value.value,
    )

  @m_revision.SET
  def _setM_revision(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJSMetaMethod::m_revision'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_revision', value, int)
    #  writes the data member int QQmlJSMetaMethod::m_revision
    self.uglySide.call('ritual_set_16QQmlJSMetaMethod10m_revision', value)

  @m_relativeFunctionIndex.SET
  def _setM_relativeFunctionIndex(
      self,
      value: RelativeFunctionIndex,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSMetaMethod::m_relativeFunctionIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSMetaMethod.RelativeFunctionIndex):
      raise TypeException(
          'm_relativeFunctionIndex', value, QQmlJSMetaMethod.RelativeFunctionIndex)
    #  writes the data member RelativeFunctionIndex
    #      QQmlJSMetaMethod::m_relativeFunctionIndex
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod23m_relativeFunctionIndex',
        value.value,
    )

  @m_otherFunctionIndex.SET
  def _setM_otherFunctionIndex(self, value: RelativeFunctionIndex) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSMetaMethod::m_otherFunctionIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSMetaMethod.RelativeFunctionIndex):
      raise TypeException(
          'm_otherFunctionIndex', value, QQmlJSMetaMethod.RelativeFunctionIndex)
    #  writes the data member RelativeFunctionIndex
    #      QQmlJSMetaMethod::m_otherFunctionIndex
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod20m_otherFunctionIndex', value.value,
    )

  @m_isCloned.SET
  def _setM_isCloned(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaMethod::m_isCloned'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCloned', value, bool)
    #  writes the data member bool QQmlJSMetaMethod::m_isCloned
    self.uglySide.call('ritual_set_16QQmlJSMetaMethod10m_isCloned', value)

  @m_isConstructor.SET
  def _setM_isConstructor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaMethod::m_isConstructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isConstructor', value, bool)
    #  writes the data member bool QQmlJSMetaMethod::m_isConstructor
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod15m_isConstructor', value,
    )

  @m_isJavaScriptFunction.SET
  def _setM_isJavaScriptFunction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaMethod::m_isJavaScriptFunction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isJavaScriptFunction', value, bool)
    #  writes the data member bool QQmlJSMetaMethod::m_isJavaScriptFunction
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod22m_isJavaScriptFunction', value,
    )

  @m_isImplicitQmlPropertyChangeSignal.SET
  def _setM_isImplicitQmlPropertyChangeSignal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isImplicitQmlPropertyChangeSignal', value, bool)
    #  writes the data member bool
    #      QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal
    self.uglySide.call(
        'ritual_set_16QQmlJSMetaMethod35m_isImplicitQmlPropertyChangeSignal',
        value,
    )

  @m_isConst.SET
  def _setM_isConst(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaMethod::m_isConst'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isConst', value, bool)
    #  writes the data member bool QQmlJSMetaMethod::m_isConst
    self.uglySide.call('ritual_set_16QQmlJSMetaMethod9m_isConst', value)

  @overload(str)
  def setMethodName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setMethodName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setMethodName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaMethod::setMethodName(const QString &name)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod13setMethodNameERK7QString', name,
    )

  @overload(WAIT['QQmlJS.SourceLocation'])
  def setSourceLocation(self, location: QQmlJS.SourceLocation) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaMethod::setSourceLocation(QQmlJS::SourceLocation location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setSourceLocation

    Parameters
    ----------

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSMetaMethod::setSourceLocation(QQmlJS::SourceLocation
    #      location)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod17setSourceLocationEN6QQmlJS14SourceLoc'
        'ationE',
        self._valueOf(location),
    )

  @overload(QQmlJSMetaParameter)
  def setReturnValue(self, returnValue: QQmlJSMetaParameter) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setReturnValue(const
    QQmlJSMetaReturnType returnValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setReturnValue

    Parameters
    ----------

    returnValue : QQmlJSMetaParameter
      Passed on as a value: Qt reads the C++ QQmlJSMetaParameter, which stays
      Python's own.
    """
    #  void QQmlJSMetaMethod::setReturnValue(const QQmlJSMetaReturnType
    #      returnValue)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod14setReturnValueE19QQmlJSMetaParameter',
        self._valueOf(returnValue),
    )

  @overload(str)
  def setReturnTypeName(self, typeName: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setReturnTypeName(const QString
    &typeName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setReturnTypeName

    Parameters
    ----------

    typeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaMethod::setReturnTypeName(const QString &typeName)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod17setReturnTypeNameERK7QString',
        typeName,
    )

  @overload(QList[QQmlJSMetaParameter])
  def setParameters(self, parameters: QList[QQmlJSMetaParameter]) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setParameters(const
    QList<QQmlJSMetaParameter> &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setParameters

    Parameters
    ----------

    parameters : QList[QQmlJSMetaParameter]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSMetaMethod::setParameters(const QList<QQmlJSMetaParameter>
    #      &parameters)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod13setParametersERK5QListI19QQmlJSMetaPa'
        'rameterE',
        self._valueOf(parameters),
    )

  @overload(QQmlSA.MethodType)
  def setMethodType(self, methodType: QQmlSA.MethodType) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setMethodType(MethodType methodType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setMethodType

    Parameters
    ----------

    methodType : QQmlSA.MethodType
      Passed on as its number.
    """
    #  void QQmlJSMetaMethod::setMethodType(MethodType methodType)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod13setMethodTypeEN6QQmlSA10MethodTypeE',
        methodType.value,
    )

  @overload(int)
  def setRevision(self, r: int) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setRevision(int r)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#setRevision

    Parameters
    ----------

    r : int
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setRevision(int r)
    self.uglySide.call('ritual_ZN16QQmlJSMetaMethod11setRevisionEi', r)

  @overload(bool)
  def setIsCloned(self, isCloned: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setIsCloned(bool isCloned)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#setIsCloned

    Parameters
    ----------

    isCloned : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setIsCloned(bool isCloned)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod11setIsClonedEb', isCloned,
    )

  @overload(bool)
  def setIsConstructor(self, isConstructor: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setIsConstructor(bool isConstructor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setIsConstructor

    Parameters
    ----------

    isConstructor : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setIsConstructor(bool isConstructor)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod16setIsConstructorEb', isConstructor,
    )

  @overload(bool)
  def setIsJavaScriptFunction(self, isJavaScriptFunction: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setIsJavaScriptFunction(bool
    isJavaScriptFunction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setIsJavaScriptFunction

    Parameters
    ----------

    isJavaScriptFunction : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setIsJavaScriptFunction(bool
    #      isJavaScriptFunction)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod23setIsJavaScriptFunctionEb',
        isJavaScriptFunction,
    )

  @overload(bool)
  def setIsImplicitQmlPropertyChangeSignal(
      self,
      isPropertyChangeSignal: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaMethod::setIsImplicitQmlPropertyChangeSignal(bool
    isPropertyChangeSignal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html

    Parameters
    ----------

    isPropertyChangeSignal : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setIsImplicitQmlPropertyChangeSignal(bool
    #      isPropertyChangeSignal)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod36setIsImplicitQmlPropertyChangeSignalE'
        'b',
        isPropertyChangeSignal,
    )

  @overload(bool)
  def setIsConst(self, isConst: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setIsConst(bool isConst)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#setIsConst

    Parameters
    ----------

    isConst : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaMethod::setIsConst(bool isConst)
    self.uglySide.call('ritual_ZN16QQmlJSMetaMethod10setIsConstEb', isConst)

  @overload(QList[QQmlJSAnnotation])
  def setAnnotations(self, annotations: QList[QQmlJSAnnotation]) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setAnnotations(QList<QQmlJSAnnotation>
    annotations)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setAnnotations

    Parameters
    ----------

    annotations : QList[QQmlJSAnnotation]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSMetaMethod::setAnnotations(QList<QQmlJSAnnotation>
    #      annotations)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod14setAnnotationsE5QListI16QQmlJSAnnotat'
        'ionE',
        self._valueOf(annotations),
    )

  @overload(RelativeFunctionIndex)
  def setJsFunctionIndex(self, index: RelativeFunctionIndex) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaMethod::setJsFunctionIndex(RelativeFunctionIndex index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setJsFunctionIndex

    Parameters
    ----------

    index : RelativeFunctionIndex
      Passed on as its number.
    """
    #  void QQmlJSMetaMethod::setJsFunctionIndex(RelativeFunctionIndex index)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod18setJsFunctionIndexENS_21RelativeFunct'
        'ionIndexE',
        index.value,
    )

  @overload(RelativeFunctionIndex)
  def setConstructorIndex(self, index: RelativeFunctionIndex) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaMethod::setConstructorIndex(RelativeFunctionIndex index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setConstructorIndex

    Parameters
    ----------

    index : RelativeFunctionIndex
      Passed on as its number.
    """
    #  void QQmlJSMetaMethod::setConstructorIndex(RelativeFunctionIndex
    #      index)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod19setConstructorIndexENS_21RelativeFunc'
        'tionIndexE',
        index.value,
    )

  @overload(RelativeFunctionIndex)
  def setMethodIndex(self, index: RelativeFunctionIndex) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::setMethodIndex(RelativeFunctionIndex
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setMethodIndex

    Parameters
    ----------

    index : RelativeFunctionIndex
      Passed on as its number.
    """
    #  void QQmlJSMetaMethod::setMethodIndex(RelativeFunctionIndex index)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod14setMethodIndexENS_21RelativeFunctionI'
        'ndexE',
        index.value,
    )

  @overload(RelativeFunctionIndex)
  def setOtherMethodIndex(self, index: RelativeFunctionIndex) -> None:
    """
    Calls Qt's 'void
    QQmlJSMetaMethod::setOtherMethodIndex(RelativeFunctionIndex index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#setOtherMethodIndex

    Parameters
    ----------

    index : RelativeFunctionIndex
      Passed on as its number.
    """
    #  void QQmlJSMetaMethod::setOtherMethodIndex(RelativeFunctionIndex
    #      index)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod19setOtherMethodIndexENS_21RelativeFunc'
        'tionIndexE',
        index.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSMetaMethod:
    """
    Gives a new QQmlJSMetaMethod made by Qt's copy constructor: a C++
    QQmlJSMetaMethod of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSMetaMethod(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSMetaMethod:
    """As '__copy__': C++ copies a QQmlJSMetaMethod whole."""
    return QQmlJSMetaMethod(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSMetaMethod::QQmlJSMetaMethod()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#QQmlJSMetaMethod
    """
    #  QQmlJSMetaMethod::QQmlJSMetaMethod()
    self._noteCreation(QQmlJSMetaMethod, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN16QQmlJSMetaMethodC1Ev',
    ))

  @overload(str)
  @overload(str, str)
  def __init__(self, name: str, returnType: str = '') -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSMetaMethod::QQmlJSMetaMethod(QString name, QString returnType)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#QQmlJSMetaMethod

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    returnType : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QQmlJSMetaMethod::QQmlJSMetaMethod(QString name, QString returnType)
    self._noteCreation(QQmlJSMetaMethod, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN16QQmlJSMetaMethodC1E7QStringS0_',
        name, returnType,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSMetaMethod) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSMetaMethod::QQmlJSMetaMethod(const
    QQmlJSMetaMethod &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsmetamethod.html#QQmlJSMetaMethod

    Parameters
    ----------

    other : QQmlJSMetaMethod
      Passed on as a value: Qt reads the C++ QQmlJSMetaMethod, which stays
      Python's own.
    """
    #  QQmlJSMetaMethod::QQmlJSMetaMethod(const QQmlJSMetaMethod &other)
    self._noteCreation(QQmlJSMetaMethod, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN16QQmlJSMetaMethodC1ERKS_',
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

  @overload(QQmlJSMetaParameter)
  def addParameter(self, p: QQmlJSMetaParameter) -> None:
    """
    Calls Qt's 'void QQmlJSMetaMethod::addParameter(const QQmlJSMetaParameter
    &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetamethod.html#addParameter

    Parameters
    ----------

    p : QQmlJSMetaParameter
      Passed on as a value: Qt reads the C++ QQmlJSMetaParameter, which stays
      Python's own.
    """
    #  void QQmlJSMetaMethod::addParameter(const QQmlJSMetaParameter &p)
    self.uglySide.call(
        'ritual_ZN16QQmlJSMetaMethod12addParameterERK19QQmlJSMetaParameter',
        self._valueOf(p),
    )

  @staticmethod
  def mutableParametersRange(*__, **_) -> Never:
    """
    Qt's 'std::pair<QList<QQmlJSMetaParameter>::iterator,
    QList<QQmlJSMetaParameter>::iterator>
    QQmlJSMetaMethod::mutableParametersRange()': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaMethod.mutableParametersRange' has no cute function "
        "yet. Qt's 'std::pair<QList<QQmlJSMetaParameter>::iterator, "
        "QList<QQmlJSMetaParameter>::iterator> "
        "QQmlJSMetaMethod::mutableParametersRange()': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def returnType(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope> QQmlJSMetaMethod::returnType()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaMethod.returnType' has no cute function yet. Qt's "
        "'QSharedPointer<const QQmlJSScope> QQmlJSMetaMethod::returnType() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def setReturnType(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaMethod::setReturnType(QWeakPointer<const
    QQmlJSScope> type)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaMethod.setReturnType' has no cute function yet. Qt's "
        "'void QQmlJSMetaMethod::setReturnType(QWeakPointer<const "
        "QQmlJSScope> type)': takes a type Python has no way to hand over "
        "yet.")


#  Qt's 'QList<QQmlJSMetaMethod>': the list of QQmlJSMetaMethod, which
#  'QList[QQmlJSMetaMethod]' gives. It is made here, so that there is one as
#  soon as there can be a QQmlJSMetaMethod.
QList.createSpecialization(
    QQmlJSMetaMethod, 'value',
    make='ritual_list_make_QQmlJSMetaMethod',
    add='ritual_list_add_QQmlJSMetaMethod',
    size='ritual_list_size_QQmlJSMetaMethod',
    at='ritual_list_at_QQmlJSMetaMethod',
    drop='ritual_list_drop_QQmlJSMetaMethod',
)


#  Qt's 'QMultiHash<QString, QQmlJSMetaMethod>', which 'QMultiHash[str,
#  QQmlJSMetaMethod]' gives. It is completed here, in the file of the class
#  whose rituals it has.
QMultiHash.createSpecialization(
    str, QQmlJSMetaMethod, 'value',
    make='ritual_map_make_QMultiHash_QString_QQmlJSMetaMethod',
    put='ritual_map_put_QMultiHash_QString_QQmlJSMetaMethod',
    size='ritual_map_size_QMultiHash_QString_QQmlJSMetaMethod',
    key='ritual_map_key_QMultiHash_QString_QQmlJSMetaMethod',
    value='ritual_map_value_QMultiHash_QString_QQmlJSMetaMethod',
    has='ritual_map_has_QMultiHash_QString_QQmlJSMetaMethod',
    get='ritual_map_get_QMultiHash_QString_QQmlJSMetaMethod',
    drop='ritual_map_drop_QMultiHash_QString_QQmlJSMetaMethod',
)


#  Qt's 'QHash<QString, QQmlJSMetaMethod>', which 'QHash[str,
#  QQmlJSMetaMethod]' gives. It is completed here, in the file of the class
#  whose rituals it has.
QHash.createSpecialization(
    str, QQmlJSMetaMethod, 'value',
    make='ritual_map_make_QHash_QString_QQmlJSMetaMethod',
    put='ritual_map_put_QHash_QString_QQmlJSMetaMethod',
    size='ritual_map_size_QHash_QString_QQmlJSMetaMethod',
    key='ritual_map_key_QHash_QString_QQmlJSMetaMethod',
    value='ritual_map_value_QHash_QString_QQmlJSMetaMethod',
    has='ritual_map_has_QHash_QString_QQmlJSMetaMethod',
    get='ritual_map_get_QHash_QString_QQmlJSMetaMethod',
    drop='ritual_map_drop_QHash_QString_QQmlJSMetaMethod',
)
