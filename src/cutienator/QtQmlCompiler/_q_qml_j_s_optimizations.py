"""
QQmlJSOptimizations binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsoptimizations_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSOptimizations to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from ..QtQml import QV4
from . import QQmlJSCompilePass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSOptimizations(QQmlJSCompilePass):
  """
  The cute side of Qt's QQmlJSOptimizations: a plain Python object standing
  in front of one C++ QQmlJSOptimizations.

  It is built on the cute 'QQmlJSCompilePass', as Qt's QQmlJSOptimizations is
  built on Qt's QQmlJSCompilePass, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJSOptimizations that has a ritual and that
  Python can call so far, 9 names in all: 'run', 'startInstruction',
  'endInstruction', 'populateBasicBlocks',
  'populateReaderLocationsTrackedTypes',
  'populateReaderLocationsReadersAndConversions', 'adjustTypes', 'canMove',
  'removeDeadStoresUntilStable'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QQmlJSOptimizations that Python can read are attributes, 1 in all:
  'm_objectAndArrayDefinitions'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSOptimizations::QQmlJSOptimizations(const
    QV4::Compiler::JSUnitGenerator *unitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations, QList<ObjectOrArrayDefinition>
    objectAndArrayDefinitions)': names 'QQmlJSCompilePass::BasicBlocks',
    which has no cute class yet.
  - Qt's 'QQmlJSOptimizations::~QQmlJSOptimizations()': the destructor:
    Python never removes a C++ QQmlJSOptimizations.
  - Qt's 'void QQmlJSOptimizations::removeReadsFromErasedInstructions(const
    QFlatMap<int, InstructionAnnotation>::const_iterator &it)': names
    'QFlatMap<int,
    QQmlJSCompilePass::InstructionAnnotation>::const_iterator', which has no
    cute class yet.

  What has no ritual
  ------------------

  1 of the 13 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QQmlJSOptimizations is created at the first use, not by
    'QQmlJSOptimizations(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSOptimizations.
  - Each name of Qt's QQmlJSOptimizations that has no cute function yet,
    '__init__', 'eraseDeadStore', 'removeReadsFromErasedInstructions', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QQmlJSOptimizations, each a class in here
  #  as in C++.

  class RegisterAccess(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSOptimizations::RegisterAccess: a plain Python
    object standing in front of one C++ QQmlJSOptimizations::RegisterAccess.

    C++ hands a QQmlJSOptimizations::RegisterAccess around as a copy, so
    every C++ QQmlJSOptimizations::RegisterAccess behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSOptimizations::RegisterAccess yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSOptimizations::RegisterAccess that Python can read are attributes,
    3 in all: 'trackedTypes', 'typeReaders', 'trackedRegister'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSOptimizations::RegisterAccess::~RegisterAccess()': the
      destructor: Python removes its C++ QQmlJSOptimizations::RegisterAccess
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSOptimizations::RegisterAccess is created at the first
      use, not by 'QQmlJSOptimizations::RegisterAccess(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSOptimizations::RegisterAccess back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSOptimizations::RegisterAccess.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSOptimizations::RegisterAccess'

    #  Qt's '~QQmlJSOptimizations::RegisterAccess()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSOptimizations::RegisterAccess
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQmlJSOptimizations14RegisterAccessD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSOptimizations::RegisterAccess, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    trackedTypes = Field()
    typeReaders = Field()
    trackedRegister = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @trackedTypes.GET
    def _getTrackedTypes(self) -> QList[QQmlJSRegisterContent]:
      """
      Reads Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSOptimizations::RegisterAccess::trackedTypes' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlJSOptimizations::RegisterAccess. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QQmlJSRegisterContent>
      #      QQmlJSOptimizations::RegisterAccess::trackedTypes
      address = self.uglySide.call(
          'ritual_get_19QQmlJSOptimizations14RegisterAccess12trackedTypes',
      )
      from . import QQmlJSRegisterContent
      return QList[QQmlJSRegisterContent]._cuteInside(address, self)

    @typeReaders.GET
    def _getTypeReaders(self) -> QHash[int, QQmlJSRegisterContent]:
      """
      Reads Qt's data member 'QHash<int, QQmlJSRegisterContent>
      QQmlJSOptimizations::RegisterAccess::typeReaders' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlJSOptimizations::RegisterAccess. It keeps this object
      alive while it is held.
      """
      #  reads the data member QHash<int, QQmlJSRegisterContent>
      #      QQmlJSOptimizations::RegisterAccess::typeReaders
      address = self.uglySide.call(
          'ritual_get_19QQmlJSOptimizations14RegisterAccess11typeReaders',
      )
      from . import QQmlJSRegisterContent
      return QHash[int, QQmlJSRegisterContent]._cuteInside(address, self)

    @trackedRegister.GET
    def _getTrackedRegister(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSOptimizations::RegisterAccess::trackedRegister'.
      """
      #  reads the data member int
      #      QQmlJSOptimizations::RegisterAccess::trackedRegister
      return self.uglySide.call(
          'ritual_get_19QQmlJSOptimizations14RegisterAccess15trackedRegiste'
          'r',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @trackedTypes.SET
    def _setTrackedTypes(self, value: QList[QQmlJSRegisterContent]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSOptimizations::RegisterAccess::trackedTypes'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJSRegisterContent](value)
      if not isinstance(value, QList[QQmlJSRegisterContent]):
        raise TypeException(
            'trackedTypes', value, QList[QQmlJSRegisterContent])
      #  writes the data member QList<QQmlJSRegisterContent>
      #      QQmlJSOptimizations::RegisterAccess::trackedTypes
      self.uglySide.call(
          'ritual_set_19QQmlJSOptimizations14RegisterAccess12trackedTypes',
          self._valueOf(value),
      )

    @typeReaders.SET
    def _setTypeReaders(
        self,
        value: QHash[int, QQmlJSRegisterContent],
    ) -> None:
      """
      Writes Qt's data member 'QHash<int, QQmlJSRegisterContent>
      QQmlJSOptimizations::RegisterAccess::typeReaders'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if isinstance(value, (list, tuple)):
        value = QHash[int, QQmlJSRegisterContent](value)
      if not isinstance(value, QHash[int, QQmlJSRegisterContent]):
        raise TypeException(
            'typeReaders', value, QHash[int, QQmlJSRegisterContent])
      #  writes the data member QHash<int, QQmlJSRegisterContent>
      #      QQmlJSOptimizations::RegisterAccess::typeReaders
      self.uglySide.call(
          'ritual_set_19QQmlJSOptimizations14RegisterAccess11typeReaders',
          self._valueOf(value),
      )

    @trackedRegister.SET
    def _setTrackedRegister(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSOptimizations::RegisterAccess::trackedRegister'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('trackedRegister', value, int)
      #  writes the data member int
      #      QQmlJSOptimizations::RegisterAccess::trackedRegister
      self.uglySide.call(
          'ritual_set_19QQmlJSOptimizations14RegisterAccess15trackedRegiste'
          'r',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RegisterAccess:
      """
      Gives a new QQmlJSOptimizations::RegisterAccess made by Qt's copy
      constructor: a C++ QQmlJSOptimizations::RegisterAccess of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSOptimizations.RegisterAccess(self)

    def __deepcopy__(self, memo: dict) -> RegisterAccess:
      """As '__copy__': C++ copies a QQmlJSOptimizations::RegisterAccess whole."""
      return QQmlJSOptimizations.RegisterAccess(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSOptimizations::RegisterAccess::RegisterAccess()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsoptimizations-registeraccess.html
      """
      #  QQmlJSOptimizations::RegisterAccess::RegisterAccess()
      self._noteCreation(
          QQmlJSOptimizations.RegisterAccess, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSOptimizations14RegisterAccessC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSOptimizations.RegisterAccess) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSOptimizations::RegisterAccess::RegisterAccess(const
      QQmlJSOptimizations::RegisterAccess &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsoptimizations-registeraccess.html

      Parameters
      ----------

      other : QQmlJSOptimizations.RegisterAccess
        Passed on as a value: Qt reads the C++
        QQmlJSOptimizations::RegisterAccess, which stays Python's own.
      """
      #  QQmlJSOptimizations::RegisterAccess::RegisterAccess(const
      #      QQmlJSOptimizations::RegisterAccess &other)
      self._noteCreation(
          QQmlJSOptimizations.RegisterAccess, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSOptimizations14RegisterAccessC1ERKS0_',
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
  __qt_class__ = 'QQmlJSOptimizations'

  #  A C++ QQmlJSOptimizations Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJSOptimizations'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSOptimizations, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_objectAndArrayDefinitions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectAndArrayDefinitions.GET
  def _getM_objectAndArrayDefinitions(
      self,
  ) -> QList[QQmlJSCompilePass.ObjectOrArrayDefinition]:
    """
    Reads Qt's data member 'QList<QQmlJSCompilePass::ObjectOrArrayDefinition>
    QQmlJSOptimizations::m_objectAndArrayDefinitions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSOptimizations. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ObjectOrArrayDefinition>
    #      QQmlJSOptimizations::m_objectAndArrayDefinitions
    address = self.uglySide.call(
        'ritual_get_19QQmlJSOptimizations27m_objectAndArrayDefinitions',
    )
    return QList[QQmlJSCompilePass.ObjectOrArrayDefinition]._cuteInside(address, self)

  @overload(int, RegisterAccess)
  def canMove(self, instructionOffset: int, access: RegisterAccess) -> bool:
    """
    Calls Qt's 'bool QQmlJSOptimizations::canMove(int instructionOffset,
    const RegisterAccess &access) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsoptimizations.html#canMove

    Parameters
    ----------

    instructionOffset : int
      Passed on as it is.

    access : RegisterAccess
      Passed on as a value: Qt reads the C++
      QQmlJSOptimizations::RegisterAccess, which stays Python's own.
    """
    #  bool QQmlJSOptimizations::canMove(int instructionOffset, const
    #      RegisterAccess &access) const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSOptimizations7canMoveEiRKNS_14RegisterAccessE',
        instructionOffset, self._valueOf(access),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectAndArrayDefinitions.SET
  def _setM_objectAndArrayDefinitions(
      self,
      value: QList[QQmlJSCompilePass.ObjectOrArrayDefinition],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QQmlJSCompilePass::ObjectOrArrayDefinition>
    QQmlJSOptimizations::m_objectAndArrayDefinitions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSCompilePass.ObjectOrArrayDefinition](value)
    if not isinstance(value, QList[QQmlJSCompilePass.ObjectOrArrayDefinition]):
      raise TypeException(
          'm_objectAndArrayDefinitions', value, QList[QQmlJSCompilePass.ObjectOrArrayDefinition])
    #  writes the data member QList<ObjectOrArrayDefinition>
    #      QQmlJSOptimizations::m_objectAndArrayDefinitions
    self.uglySide.call(
        'ritual_set_19QQmlJSOptimizations27m_objectAndArrayDefinitions',
        self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlJSOptimizations::QQmlJSOptimizations(const
    QV4::Compiler::JSUnitGenerator *unitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations, QList<ObjectOrArrayDefinition>
    objectAndArrayDefinitions)': names 'QQmlJSCompilePass::BasicBlocks',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSOptimizations.__init__' has no cute function yet. Qt's "
        "'QQmlJSOptimizations::QQmlJSOptimizations(const "
        "QV4::Compiler::JSUnitGenerator *unitGenerator, const "
        "QQmlJSTypeResolver *typeResolver, QQmlJSLogger *logger, const "
        "BasicBlocks &basicBlocks, const InstructionAnnotations "
        "&annotations, QList<ObjectOrArrayDefinition> "
        "objectAndArrayDefinitions)': names "
        "'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.")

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

  @overload(QQmlJSCompilePass.Function)
  @overload(NoneType)
  def run(
      self,
      function: Optional[QQmlJSCompilePass.Function],
  ) -> QQmlJSCompilePass.BlocksAndAnnotations:
    """
    Calls Qt's 'BlocksAndAnnotations QQmlJSOptimizations::run(const Function
    *function)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsoptimizations.html#run

    Parameters
    ----------

    function : Optional[QQmlJSCompilePass.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlJSCompilePass.BlocksAndAnnotations
      A new cute QQmlJSCompilePass::BlocksAndAnnotations around the copy Qt
      gave back. Python owns it.
    """
    #  BlocksAndAnnotations QQmlJSOptimizations::run(const Function
    #      *function)
    address = self.uglySide.call(
        'ritual_ZN19QQmlJSOptimizations3runEPKN17QQmlJSCompilePass8Function'
        'E',
        self._addressOf(function),
    )
    return QQmlJSCompilePass.BlocksAndAnnotations._cuteOwning(address)

  @overload(QV4.Moth.Instr.Type)
  def startInstruction(
      self,
      a0: QV4.Moth.Instr.Type,
  ) -> QV4.Moth.ByteCodeHandler.Verdict:
    """
    Calls Qt's 'QV4::Moth::ByteCodeHandler::Verdict
    QQmlJSOptimizations::startInstruction(QV4::Moth::Instr::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html#startInstruction

    Parameters
    ----------

    a0 : QV4.Moth.Instr.Type
      Passed on as its number.

    Returns
    -------

    QV4.Moth.ByteCodeHandler.Verdict
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QV4.Moth.ByteCodeHandler.Verdict(number)' gives.
    """
    #  QV4::Moth::ByteCodeHandler::Verdict
    #      QQmlJSOptimizations::startInstruction(QV4::Moth::Instr::Type a0)
    ritual = (
        'ritual_ZN19QQmlJSOptimizations16startInstructionEN3QV44Moth5Instr4'
        'TypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSOptimizations16startInstructionEN3QV44Moth5'
          'Instr4TypeE')
    return QV4.Moth.ByteCodeHandler.Verdict(self.uglySide.call(
        ritual, a0.value,
    ))

  @overload(QV4.Moth.Instr.Type)
  def endInstruction(self, a0: QV4.Moth.Instr.Type) -> None:
    """
    Calls Qt's 'void
    QQmlJSOptimizations::endInstruction(QV4::Moth::Instr::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html#endInstruction

    Parameters
    ----------

    a0 : QV4.Moth.Instr.Type
      Passed on as its number.
    """
    #  void QQmlJSOptimizations::endInstruction(QV4::Moth::Instr::Type a0)
    ritual = (
        'ritual_ZN19QQmlJSOptimizations14endInstructionEN3QV44Moth5Instr4Ty'
        'peE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSOptimizations14endInstructionEN3QV44Moth5In'
          'str4TypeE')
    self.uglySide.call(ritual, a0.value)

  def populateBasicBlocks(self) -> None:
    """
    Calls Qt's 'void QQmlJSOptimizations::populateBasicBlocks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html#populateBasicBlocks
    """
    #  void QQmlJSOptimizations::populateBasicBlocks()
    self.uglySide.call(
        'ritual_ZN19QQmlJSOptimizations19populateBasicBlocksEv',
    )

  def populateReaderLocationsTrackedTypes(self) -> None:
    """
    Calls Qt's 'void
    QQmlJSOptimizations::populateReaderLocationsTrackedTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html
    """
    #  void QQmlJSOptimizations::populateReaderLocationsTrackedTypes()
    self.uglySide.call(
        'ritual_ZN19QQmlJSOptimizations35populateReaderLocationsTrackedType'
        'sEv',
    )

  def populateReaderLocationsReadersAndConversions(self) -> None:
    """
    Calls Qt's 'void
    QQmlJSOptimizations::populateReaderLocationsReadersAndConversions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html
    """
    #  void
    #      QQmlJSOptimizations::populateReaderLocationsReadersAndConversions(
    #      )
    self.uglySide.call(
        'ritual_ZN19QQmlJSOptimizations44populateReaderLocationsReadersAndC'
        'onversionsEv',
    )

  def adjustTypes(self) -> None:
    """
    Calls Qt's 'void QQmlJSOptimizations::adjustTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html#adjustTypes
    """
    #  void QQmlJSOptimizations::adjustTypes()
    self.uglySide.call('ritual_ZN19QQmlJSOptimizations11adjustTypesEv')

  def removeDeadStoresUntilStable(self) -> None:
    """
    Calls Qt's 'void QQmlJSOptimizations::removeDeadStoresUntilStable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsoptimizations.html
    """
    #  void QQmlJSOptimizations::removeDeadStoresUntilStable()
    self.uglySide.call(
        'ritual_ZN19QQmlJSOptimizations27removeDeadStoresUntilStableEv',
    )

  @staticmethod
  def eraseDeadStore(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSOptimizations::eraseDeadStore(const
    InstructionAnnotations::iterator &it, bool &erasedReaders)': the compiler
    refuses its ritual as it would be written here: use of undeclared
    identifier 'InstructionAnnotations'; did you mean
    'CuteQQmlJSOptimizations::InstructionAnnotations'?.
    """
    raise NotImplementedError(
        "'QQmlJSOptimizations.eraseDeadStore' has no cute function yet. "
        "Qt's 'bool QQmlJSOptimizations::eraseDeadStore(const "
        "InstructionAnnotations::iterator &it, bool &erasedReaders)': the "
        "compiler refuses its ritual as it would be written here: use of "
        "undeclared identifier 'InstructionAnnotations'; did you mean "
        "'CuteQQmlJSOptimizations::InstructionAnnotations'?.")

  @staticmethod
  def removeReadsFromErasedInstructions(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSOptimizations::removeReadsFromErasedInstructions(const
    QFlatMap<int, InstructionAnnotation>::const_iterator &it)': names
    'QFlatMap<int,
    QQmlJSCompilePass::InstructionAnnotation>::const_iterator', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSOptimizations.removeReadsFromErasedInstructions' has no "
        "cute function yet. Qt's 'void "
        "QQmlJSOptimizations::removeReadsFromErasedInstructions(const "
        "QFlatMap<int, InstructionAnnotation>::const_iterator &it)': names "
        "'QFlatMap<int, "
        "QQmlJSCompilePass::InstructionAnnotation>::const_iterator', which "
        "has no cute class yet.")
