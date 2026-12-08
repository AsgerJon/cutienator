"""
QQuickUntypedDeferredPointer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickdeferredpointer_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickUntypedDeferredPointer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QQuickUntypedDeferredPointer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickUntypedDeferredPointer: a plain Python object
  standing in front of one C++ QQuickUntypedDeferredPointer.

  What exists
  -----------

  Every function of Qt's QQuickUntypedDeferredPointer that has a ritual and
  that Python can call so far, 7 names in all: 'deferredState',
  'clearDeferredState', 'wasExecuted', 'setExecuted', 'isExecuting',
  'setExecuting', 'data'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickUntypedDeferredPointer
    &QQuickUntypedDeferredPointer::operator=(void *v)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QQuickUntypedDeferredPointer::~QQuickUntypedDeferredPointer()': the
    destructor: Python never removes a C++ QQuickUntypedDeferredPointer.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQuickUntypedDeferredPointer is created at the first use, not by
    'QQuickUntypedDeferredPointer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickUntypedDeferredPointer.
  """

  #  The classes Qt writes inside QQuickUntypedDeferredPointer, each a class
  #  in here as in C++.

  class DeferredState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickUntypedDeferredPointer::DeferredState: a
    plain Python object standing in front of one C++
    QQuickUntypedDeferredPointer::DeferredState.

    C++ hands a QQuickUntypedDeferredPointer::DeferredState around as a copy,
    so every C++ QQuickUntypedDeferredPointer::DeferredState behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickUntypedDeferredPointer::DeferredState yet. None
    can be made from Python: one comes out of a function of another class
    that gives one back. The data members of Qt's
    QQuickUntypedDeferredPointer::DeferredState that Python can read are
    attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickUntypedDeferredPointer::DeferredState::~DeferredState()':
      the destructor: Python removes its C++
      QQuickUntypedDeferredPointer::DeferredState by it, and has no other use
      for it.
    - Qt's 'writes the data member void *
      QQuickUntypedDeferredPointer::DeferredState::value': a data member of a
      type Python has no way to hand over yet.

    What has no ritual
    ------------------

    2 of the 3 functions Qt declares: 2 the compiler refuses code it writes
    itself for the class, where the file stands, and names no line of the
    ritual.

    What to expect
    --------------

    - The C++ QQuickUntypedDeferredPointer::DeferredState is created at the
      first use, not by 'QQuickUntypedDeferredPointer::DeferredState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickUntypedDeferredPointer::DeferredState back
      gives a copy the ritual made for Python, in a new cute
      QQuickUntypedDeferredPointer::DeferredState.
    - Each name of Qt's QQuickUntypedDeferredPointer::DeferredState that has
      no cute function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickUntypedDeferredPointer::DeferredState'

    #  Qt's '~QQuickUntypedDeferredPointer::DeferredState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickUntypedDeferredPointer::DeferredState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QQuickUntypedDeferredPointer13DeferredStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickUntypedDeferredPointer::DeferredState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> Optional[int]:
      """
      Reads Qt's data member 'void *
      QQuickUntypedDeferredPointer::DeferredState::value'.
      """
      #  reads the data member void *
      #      QQuickUntypedDeferredPointer::DeferredState::value
      return self.uglySide.call(
          'ritual_get_28QQuickUntypedDeferredPointer13DeferredState5value',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      - Qt's
        'QQuickUntypedDeferredPointer::DeferredState::DeferredState(const
        QQuickUntypedDeferredPointer::DeferredState &other)': the compiler
        refuses code it writes itself for the class, where the file stands,
        and names no line of the ritual: call to deleted constructor of
        'QQmlComponentPrivate::ConstructionState'.
      - Qt's 'QQuickUntypedDeferredPointer::DeferredState::DeferredState()':
        the compiler refuses code it writes itself for the class, where the
        file stands, and names no line of the ritual: call to deleted
        constructor of 'QQmlComponentPrivate::ConstructionState'.
      """
      raise NotImplementedError(
          "'QQuickUntypedDeferredPointer.DeferredState.__init__' has no "
          "cute function yet. Qt's "
          "'QQuickUntypedDeferredPointer::DeferredState::DeferredState(const"
          " QQuickUntypedDeferredPointer::DeferredState &other)': the "
          "compiler refuses code it writes itself for the class, where the "
          "file stands, and names no line of the ritual: call to deleted "
          "constructor of 'QQmlComponentPrivate::ConstructionState'. Qt's "
          "'QQuickUntypedDeferredPointer::DeferredState::DeferredState()': "
          "the compiler refuses code it writes itself for the class, where "
          "the file stands, and names no line of the ritual: call to "
          "deleted constructor of 'QQmlComponentPrivate::ConstructionState'."
      )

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
  __qt_class__ = 'QQuickUntypedDeferredPointer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def deferredState(self) -> Optional[int]:
    """
    Calls Qt's 'QQmlComponentPrivate::DeferredState
    *QQuickUntypedDeferredPointer::deferredState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#deferredState

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQmlComponentPrivate::DeferredState *', as
      a number; None when Qt gave back no address.
    """
    #  QQmlComponentPrivate::DeferredState
    #      *QQuickUntypedDeferredPointer::deferredState() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickUntypedDeferredPointer13deferredStateEv',
    )

  def wasExecuted(self) -> bool:
    """
    Calls Qt's 'bool QQuickUntypedDeferredPointer::wasExecuted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#wasExecuted
    """
    #  bool QQuickUntypedDeferredPointer::wasExecuted() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickUntypedDeferredPointer11wasExecutedEv',
    )

  def isExecuting(self) -> bool:
    """
    Calls Qt's 'bool QQuickUntypedDeferredPointer::isExecuting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#isExecuting
    """
    #  bool QQuickUntypedDeferredPointer::isExecuting() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickUntypedDeferredPointer11isExecutingEv',
    )

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'void *QQuickUntypedDeferredPointer::data() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QQuickUntypedDeferredPointer::data() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickUntypedDeferredPointer4dataEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setExecuted(self) -> None:
    """
    Calls Qt's 'void QQuickUntypedDeferredPointer::setExecuted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#setExecuted
    """
    #  void QQuickUntypedDeferredPointer::setExecuted()
    self.uglySide.call(
        'ritual_ZN28QQuickUntypedDeferredPointer11setExecutedEv',
    )

  @overload(bool)
  def setExecuting(self, b: bool) -> bool:
    """
    Calls Qt's 'bool QQuickUntypedDeferredPointer::setExecuting(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html#setExecuting

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  bool QQuickUntypedDeferredPointer::setExecuting(bool b)
    return self.uglySide.call(
        'ritual_ZN28QQuickUntypedDeferredPointer12setExecutingEb', b,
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
    Notes what was given, for Qt's
    'QQuickUntypedDeferredPointer::QQuickUntypedDeferredPointer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html
    """
    #  QQuickUntypedDeferredPointer::QQuickUntypedDeferredPointer()
    self._noteCreation(
        QQuickUntypedDeferredPointer, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN28QQuickUntypedDeferredPointerC1Ev',
        ))

  @overload(object)
  def __init__(self, v: object) -> None:
    """
    Notes what was given, for Qt's
    'QQuickUntypedDeferredPointer::QQuickUntypedDeferredPointer(void *v)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html

    Parameters
    ----------

    v : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  QQuickUntypedDeferredPointer::QQuickUntypedDeferredPointer(void *v)
    v = self._memoryOf(v, None, True)
    self._noteCreation(
        QQuickUntypedDeferredPointer, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN28QQuickUntypedDeferredPointerC1EPv',
            v[0],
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

  def clearDeferredState(self) -> None:
    """
    Calls Qt's 'void QQuickUntypedDeferredPointer::clearDeferredState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickuntypeddeferredpointer.html
    """
    #  void QQuickUntypedDeferredPointer::clearDeferredState()
    self.uglySide.call(
        'ritual_ZN28QQuickUntypedDeferredPointer18clearDeferredStateEv',
    )
