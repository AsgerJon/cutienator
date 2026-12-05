"""
QQmlJSShadowCheck binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsshadowcheck_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSShadowCheck to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from ..QtQml import QV4
from . import QQmlJSCompilePass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSRegisterContent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSRegisterContent = WAIT['QQmlJSRegisterContent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSShadowCheck(QQmlJSCompilePass):
  """
  The cute side of Qt's QQmlJSShadowCheck: a plain Python object standing in
  front of one C++ QQmlJSShadowCheck.

  It is built on the cute 'QQmlJSCompilePass', as Qt's QQmlJSShadowCheck is
  built on Qt's QQmlJSCompilePass, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJSShadowCheck that has a ritual and that Python
  can call so far, 14 names in all: 'run', 'handleStore',
  'generate_LoadProperty', 'generate_GetLookup',
  'generate_GetOptionalLookup', 'generate_StoreProperty',
  'generate_SetLookup', 'generate_CallProperty',
  'generate_CallPropertyLookup', 'startInstruction', 'endInstruction',
  'checkShadowing', 'checkResettable', 'checkBaseType'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQmlJSShadowCheck that Python can read are
  attributes, 4 in all: 'm_resettableStores', 'm_baseTypes',
  'm_adjustedTypes', 'm_state'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSShadowCheck::QQmlJSShadowCheck(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.
  - Qt's 'QQmlJSShadowCheck::~QQmlJSShadowCheck()': the destructor: Python
    never removes a C++ QQmlJSShadowCheck.

  What to expect
  --------------

  - The C++ QQmlJSShadowCheck is created at the first use, not by
    'QQmlJSShadowCheck(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSShadowCheck.
  - Each name of Qt's QQmlJSShadowCheck that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQmlJSShadowCheck, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Shadowability(CuteNum):
    """
    The enum 'QQmlJSShadowCheck::Shadowability' of Qt, with the 2 names Qt
    gives in it.
    """

    NotShadowable = Kee[int](0)
    Shadowable = Kee[int](1)

  #  The classes Qt writes inside QQmlJSShadowCheck, each a class in here as
  #  in C++.

  class ResettableStore(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSShadowCheck::ResettableStore: a plain Python
    object standing in front of one C++ QQmlJSShadowCheck::ResettableStore.

    C++ hands a QQmlJSShadowCheck::ResettableStore around as a copy, so every
    C++ QQmlJSShadowCheck::ResettableStore behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlJSShadowCheck::ResettableStore yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSShadowCheck::ResettableStore that Python can read are attributes, 2
    in all: 'accumulatorIn', 'instructionOffset'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSShadowCheck::ResettableStore::~ResettableStore()': the
      destructor: Python removes its C++ QQmlJSShadowCheck::ResettableStore
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSShadowCheck::ResettableStore is created at the first use,
      not by 'QQmlJSShadowCheck::ResettableStore(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSShadowCheck::ResettableStore back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSShadowCheck::ResettableStore.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSShadowCheck::ResettableStore'

    #  Qt's '~QQmlJSShadowCheck::ResettableStore()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSShadowCheck::ResettableStore
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlJSShadowCheck15ResettableStoreD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSShadowCheck::ResettableStore, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    accumulatorIn = Field()
    instructionOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @accumulatorIn.GET
    def _getAccumulatorIn(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSShadowCheck::ResettableStore::accumulatorIn' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlJSShadowCheck::ResettableStore. It keeps this object
      alive while it is held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSShadowCheck::ResettableStore::accumulatorIn
      address = self.uglySide.call(
          'ritual_get_17QQmlJSShadowCheck15ResettableStore13accumulatorIn',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @instructionOffset.GET
    def _getInstructionOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSShadowCheck::ResettableStore::instructionOffset'.
      """
      #  reads the data member int
      #      QQmlJSShadowCheck::ResettableStore::instructionOffset
      return self.uglySide.call(
          'ritual_get_17QQmlJSShadowCheck15ResettableStore17instructionOffs'
          'et',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @accumulatorIn.SET
    def _setAccumulatorIn(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSShadowCheck::ResettableStore::accumulatorIn'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException('accumulatorIn', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSShadowCheck::ResettableStore::accumulatorIn
      self.uglySide.call(
          'ritual_set_17QQmlJSShadowCheck15ResettableStore13accumulatorIn',
          self._valueOf(value),
      )

    @instructionOffset.SET
    def _setInstructionOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSShadowCheck::ResettableStore::instructionOffset'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('instructionOffset', value, int)
      #  writes the data member int
      #      QQmlJSShadowCheck::ResettableStore::instructionOffset
      self.uglySide.call(
          'ritual_set_17QQmlJSShadowCheck15ResettableStore17instructionOffs'
          'et',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResettableStore:
      """
      Gives a new QQmlJSShadowCheck::ResettableStore made by Qt's copy
      constructor: a C++ QQmlJSShadowCheck::ResettableStore of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSShadowCheck.ResettableStore(self)

    def __deepcopy__(self, memo: dict) -> ResettableStore:
      """As '__copy__': C++ copies a QQmlJSShadowCheck::ResettableStore whole."""
      return QQmlJSShadowCheck.ResettableStore(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSShadowCheck::ResettableStore::ResettableStore()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsshadowcheck-resettablestore.html
      """
      #  QQmlJSShadowCheck::ResettableStore::ResettableStore()
      self._noteCreation(
          QQmlJSShadowCheck.ResettableStore, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSShadowCheck15ResettableStoreC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSShadowCheck.ResettableStore) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSShadowCheck::ResettableStore::ResettableStore(const
      QQmlJSShadowCheck::ResettableStore &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsshadowcheck-resettablestore.html

      Parameters
      ----------

      other : QQmlJSShadowCheck.ResettableStore
        Passed on as a value: Qt reads the C++
        QQmlJSShadowCheck::ResettableStore, which stays Python's own.
      """
      #  QQmlJSShadowCheck::ResettableStore::ResettableStore(const
      #      QQmlJSShadowCheck::ResettableStore &other)
      self._noteCreation(
          QQmlJSShadowCheck.ResettableStore, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSShadowCheck15ResettableStoreC1ERKS0_',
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

  #  Qt's 'QList<QQmlJSShadowCheck::ResettableStore>': the list of
  #  QQmlJSShadowCheck::ResettableStore, which 'QList[ResettableStore]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQmlJSShadowCheck::ResettableStore.
  QList.createSpecialization(
      ResettableStore, 'value',
      make='ritual_list_make_QQmlJSShadowCheck__ResettableStore',
      add='ritual_list_add_QQmlJSShadowCheck__ResettableStore',
      size='ritual_list_size_QQmlJSShadowCheck__ResettableStore',
      at='ritual_list_at_QQmlJSShadowCheck__ResettableStore',
      drop='ritual_list_drop_QQmlJSShadowCheck__ResettableStore',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSShadowCheck'

  #  A C++ QQmlJSShadowCheck Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJSShadowCheck'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSShadowCheck, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_resettableStores = Field()
  m_baseTypes = Field()
  m_adjustedTypes = Field()
  m_state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resettableStores.GET
  def _getM_resettableStores(self) -> QList[ResettableStore]:
    """
    Reads Qt's data member 'QList<QQmlJSShadowCheck::ResettableStore>
    QQmlJSShadowCheck::m_resettableStores' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJSShadowCheck. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ResettableStore>
    #      QQmlJSShadowCheck::m_resettableStores
    address = self.uglySide.call(
        'ritual_get_17QQmlJSShadowCheck18m_resettableStores',
    )
    return QList[QQmlJSShadowCheck.ResettableStore]._cuteInside(address, self)

  @m_baseTypes.GET
  def _getM_baseTypes(self) -> QList[QQmlJSRegisterContent]:
    """
    Reads Qt's data member 'QList<QQmlJSRegisterContent>
    QQmlJSShadowCheck::m_baseTypes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSShadowCheck. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSRegisterContent>
    #      QQmlJSShadowCheck::m_baseTypes
    address = self.uglySide.call(
        'ritual_get_17QQmlJSShadowCheck11m_baseTypes',
    )
    from . import QQmlJSRegisterContent
    return QList[QQmlJSRegisterContent]._cuteInside(address, self)

  @m_adjustedTypes.GET
  def _getM_adjustedTypes(self) -> QSet[QQmlJSRegisterContent]:
    """
    Reads Qt's data member 'QSet<QQmlJSRegisterContent>
    QQmlJSShadowCheck::m_adjustedTypes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJSShadowCheck. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQmlJSRegisterContent>
    #      QQmlJSShadowCheck::m_adjustedTypes
    address = self.uglySide.call(
        'ritual_get_17QQmlJSShadowCheck15m_adjustedTypes',
    )
    from . import QQmlJSRegisterContent
    return QSet[QQmlJSRegisterContent]._cuteInside(address, self)

  @m_state.GET
  def _getM_state(self) -> QQmlJSCompilePass.State:
    """
    Reads Qt's data member 'QQmlJSCompilePass::State
    QQmlJSShadowCheck::m_state' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlJSShadowCheck. It
    keeps this object alive while it is held.
    """
    #  reads the data member State QQmlJSShadowCheck::m_state
    address = self.uglySide.call('ritual_get_17QQmlJSShadowCheck7m_state')
    return QQmlJSCompilePass.State._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resettableStores.SET
  def _setM_resettableStores(self, value: QList[ResettableStore]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSShadowCheck::ResettableStore>
    QQmlJSShadowCheck::m_resettableStores'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSShadowCheck.ResettableStore](value)
    if not isinstance(value, QList[QQmlJSShadowCheck.ResettableStore]):
      raise TypeException(
          'm_resettableStores', value, QList[QQmlJSShadowCheck.ResettableStore])
    #  writes the data member QList<ResettableStore>
    #      QQmlJSShadowCheck::m_resettableStores
    self.uglySide.call(
        'ritual_set_17QQmlJSShadowCheck18m_resettableStores',
        self._valueOf(value),
    )

  @m_baseTypes.SET
  def _setM_baseTypes(self, value: QList[QQmlJSRegisterContent]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSRegisterContent>
    QQmlJSShadowCheck::m_baseTypes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSRegisterContent
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSRegisterContent](value)
    if not isinstance(value, QList[QQmlJSRegisterContent]):
      raise TypeException('m_baseTypes', value, QList[QQmlJSRegisterContent])
    #  writes the data member QList<QQmlJSRegisterContent>
    #      QQmlJSShadowCheck::m_baseTypes
    self.uglySide.call(
        'ritual_set_17QQmlJSShadowCheck11m_baseTypes', self._valueOf(value),
    )

  @m_adjustedTypes.SET
  def _setM_adjustedTypes(self, value: QSet[QQmlJSRegisterContent]) -> None:
    """
    Writes Qt's data member 'QSet<QQmlJSRegisterContent>
    QQmlJSShadowCheck::m_adjustedTypes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlJSRegisterContent
    if isinstance(value, (list, tuple)):
      value = QSet[QQmlJSRegisterContent](value)
    if not isinstance(value, QSet[QQmlJSRegisterContent]):
      raise TypeException(
          'm_adjustedTypes', value, QSet[QQmlJSRegisterContent])
    #  writes the data member QSet<QQmlJSRegisterContent>
    #      QQmlJSShadowCheck::m_adjustedTypes
    self.uglySide.call(
        'ritual_set_17QQmlJSShadowCheck15m_adjustedTypes',
        self._valueOf(value),
    )

  @m_state.SET
  def _setM_state(self, value: QQmlJSCompilePass.State) -> None:
    """
    Writes Qt's data member 'QQmlJSCompilePass::State
    QQmlJSShadowCheck::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSCompilePass.State):
      raise TypeException('m_state', value, QQmlJSCompilePass.State)
    #  writes the data member State QQmlJSShadowCheck::m_state
    self.uglySide.call(
        'ritual_set_17QQmlJSShadowCheck7m_state', self._valueOf(value),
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
    Qt's 'QQmlJSShadowCheck::QQmlJSShadowCheck(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSShadowCheck.__init__' has no cute function yet. Qt's "
        "'QQmlJSShadowCheck::QQmlJSShadowCheck(const "
        "QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const "
        "QQmlJSTypeResolver *typeResolver, QQmlJSLogger *logger, const "
        "BasicBlocks &basicBlocks, const InstructionAnnotations "
        "&annotations)': names 'QQmlJSCompilePass::BasicBlocks', which has "
        "no cute class yet.")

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
    Calls Qt's 'BlocksAndAnnotations QQmlJSShadowCheck::run(const Function
    *function)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsshadowcheck.html#run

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
    #  BlocksAndAnnotations QQmlJSShadowCheck::run(const Function *function)
    address = self.uglySide.call(
        'ritual_ZN17QQmlJSShadowCheck3runEPKN17QQmlJSCompilePass8FunctionE',
        self._addressOf(function),
    )
    return QQmlJSCompilePass.BlocksAndAnnotations._cuteOwning(address)

  @overload(int, str)
  def handleStore(self, base: int, memberName: str) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::handleStore(int base, const QString
    &memberName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsshadowcheck.html#handleStore

    Parameters
    ----------

    base : int
      Passed on as it is.

    memberName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSShadowCheck::handleStore(int base, const QString
    #      &memberName)
    self.uglySide.call(
        'ritual_ZN17QQmlJSShadowCheck11handleStoreEiRK7QString',
        base, memberName,
    )

  @overload(int)
  def generate_LoadProperty(self, nameIndex: int) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_LoadProperty(int
    nameIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_LoadProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_LoadProperty(int nameIndex)
    ritual = 'ritual_ZN17QQmlJSShadowCheck21generate_LoadPropertyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSShadowCheck21generate_LoadPropertyEi'
    self.uglySide.call(ritual, nameIndex)

  @overload(int)
  def generate_GetLookup(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_GetLookup(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_GetLookup

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_GetLookup(int index)
    ritual = 'ritual_ZN17QQmlJSShadowCheck18generate_GetLookupEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSShadowCheck18generate_GetLookupEi'
    self.uglySide.call(ritual, index)

  @overload(int, int)
  def generate_GetOptionalLookup(self, index: int, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_GetOptionalLookup(int index,
    int offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_GetOptionalLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_GetOptionalLookup(int index, int
    #      offset)
    ritual = 'ritual_ZN17QQmlJSShadowCheck26generate_GetOptionalLookupEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSShadowCheck26generate_GetOptionalLookupEii')
    self.uglySide.call(ritual, index, offset)

  @overload(int, int)
  def generate_StoreProperty(self, nameIndex: int, base: int) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_StoreProperty(int nameIndex,
    int base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_StoreProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    base : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_StoreProperty(int nameIndex, int
    #      base)
    ritual = 'ritual_ZN17QQmlJSShadowCheck22generate_StorePropertyEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSShadowCheck22generate_StorePropertyEii'
    self.uglySide.call(ritual, nameIndex, base)

  @overload(int, int)
  def generate_SetLookup(self, index: int, base: int) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_SetLookup(int index, int
    base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_SetLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    base : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_SetLookup(int index, int base)
    ritual = 'ritual_ZN17QQmlJSShadowCheck18generate_SetLookupEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSShadowCheck18generate_SetLookupEii'
    self.uglySide.call(ritual, index, base)

  @overload(int, int, int, int)
  def generate_CallProperty(
      self,
      nameIndex: int,
      base: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_CallProperty(int nameIndex,
    int base, int argc, int argv)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_CallProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    base : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_CallProperty(int nameIndex, int base,
    #      int argc, int argv)
    ritual = 'ritual_ZN17QQmlJSShadowCheck21generate_CallPropertyEiiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSShadowCheck21generate_CallPropertyEiiii'
    self.uglySide.call(ritual, nameIndex, base, argc, argv)

  @overload(int, int, int, int)
  def generate_CallPropertyLookup(
      self,
      nameIndex: int,
      base: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::generate_CallPropertyLookup(int
    nameIndex, int base, int argc, int argv)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#generate_CallPropertyLookup

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    base : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::generate_CallPropertyLookup(int nameIndex, int
    #      base, int argc, int argv)
    ritual = 'ritual_ZN17QQmlJSShadowCheck27generate_CallPropertyLookupEiiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSShadowCheck27generate_CallPropertyLookupEii'
          'ii')
    self.uglySide.call(ritual, nameIndex, base, argc, argv)

  @overload(QV4.Moth.Instr.Type)
  def startInstruction(
      self,
      Type: QV4.Moth.Instr.Type,
  ) -> QV4.Moth.ByteCodeHandler.Verdict:
    """
    Calls Qt's 'QV4::Moth::ByteCodeHandler::Verdict
    QQmlJSShadowCheck::startInstruction(QV4::Moth::Instr::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#startInstruction

    Parameters
    ----------

    Type : QV4.Moth.Instr.Type
      Passed on as its number.

    Returns
    -------

    QV4.Moth.ByteCodeHandler.Verdict
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QV4.Moth.ByteCodeHandler.Verdict(number)' gives.
    """
    #  QV4::Moth::ByteCodeHandler::Verdict
    #      QQmlJSShadowCheck::startInstruction(QV4::Moth::Instr::Type a0)
    ritual = (
        'ritual_ZN17QQmlJSShadowCheck16startInstructionEN3QV44Moth5Instr4Ty'
        'peE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSShadowCheck16startInstructionEN3QV44Moth5In'
          'str4TypeE')
    return QV4.Moth.ByteCodeHandler.Verdict(self.uglySide.call(
        ritual, Type.value,
    ))

  @overload(QV4.Moth.Instr.Type)
  def endInstruction(self, Type: QV4.Moth.Instr.Type) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::endInstruction(QV4::Moth::Instr::Type
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#endInstruction

    Parameters
    ----------

    Type : QV4.Moth.Instr.Type
      Passed on as its number.
    """
    #  void QQmlJSShadowCheck::endInstruction(QV4::Moth::Instr::Type a0)
    ritual = (
        'ritual_ZN17QQmlJSShadowCheck14endInstructionEN3QV44Moth5Instr4Type'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSShadowCheck14endInstructionEN3QV44Moth5Inst'
          'r4TypeE')
    self.uglySide.call(ritual, Type.value)

  @overload(QQmlJSRegisterContent, str, int)
  def checkShadowing(
      self,
      baseType: QQmlJSRegisterContent,
      propertyName: str,
      baseRegister: int,
  ) -> Shadowability:
    """
    Calls Qt's 'Shadowability
    QQmlJSShadowCheck::checkShadowing(QQmlJSRegisterContent baseType, const
    QString &propertyName, int baseRegister)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#checkShadowing

    Parameters
    ----------

    baseType : QQmlJSRegisterContent
      Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
      stays Python's own.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    baseRegister : int
      Passed on as it is.

    Returns
    -------

    Shadowability
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Shadowability(number)'
      gives.
    """
    #  Shadowability QQmlJSShadowCheck::checkShadowing(QQmlJSRegisterContent
    #      baseType, const QString &propertyName, int baseRegister)
    return QQmlJSShadowCheck.Shadowability(self.uglySide.call(
        'ritual_ZN17QQmlJSShadowCheck14checkShadowingE21QQmlJSRegisterConte'
        'ntRK7QStringi',
        self._valueOf(baseType), propertyName, baseRegister,
    ))

  @overload(QQmlJSRegisterContent, int)
  def checkResettable(
      self,
      accumulatorIn: QQmlJSRegisterContent,
      instructionOffset: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSShadowCheck::checkResettable(QQmlJSRegisterContent
    accumulatorIn, int instructionOffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#checkResettable

    Parameters
    ----------

    accumulatorIn : QQmlJSRegisterContent
      Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
      stays Python's own.

    instructionOffset : int
      Passed on as it is.
    """
    #  void QQmlJSShadowCheck::checkResettable(QQmlJSRegisterContent
    #      accumulatorIn, int instructionOffset)
    self.uglySide.call(
        'ritual_ZN17QQmlJSShadowCheck15checkResettableE21QQmlJSRegisterCont'
        'enti',
        self._valueOf(accumulatorIn), instructionOffset,
    )

  @overload(QQmlJSRegisterContent)
  def checkBaseType(self, baseType: QQmlJSRegisterContent) -> Shadowability:
    """
    Calls Qt's 'Shadowability
    QQmlJSShadowCheck::checkBaseType(QQmlJSRegisterContent baseType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsshadowcheck.html#checkBaseType

    Parameters
    ----------

    baseType : QQmlJSRegisterContent
      Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
      stays Python's own.

    Returns
    -------

    Shadowability
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Shadowability(number)'
      gives.
    """
    #  Shadowability QQmlJSShadowCheck::checkBaseType(QQmlJSRegisterContent
    #      baseType)
    return QQmlJSShadowCheck.Shadowability(self.uglySide.call(
        'ritual_ZN17QQmlJSShadowCheck13checkBaseTypeE21QQmlJSRegisterConten'
        't',
        self._valueOf(baseType),
    ))
