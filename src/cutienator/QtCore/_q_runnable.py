"""
QRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRunnable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRunnable: a plain Python object standing in front of
  one C++ QRunnable.

  What exists
  -----------

  Every function of Qt's QRunnable that has a ritual and that Python can call
  so far, 4 names in all: 'run', 'autoDelete', 'setAutoDelete',
  'warnNullCallable'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QRunnable that Python can read are attributes, 1
  in all: 'm_autoDelete'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRunnable::~QRunnable()': the destructor: Python never removes a
    C++ QRunnable.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 3 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QRunnable is created at the first use, not by 'QRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRunnable.
  - Each name of Qt's QRunnable that has no cute function yet, 'create',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The classes Qt writes inside QRunnable, each a class in here as in C++.

  class QGenericRunnable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRunnable::QGenericRunnable: a plain Python object
    standing in front of one C++ QRunnable::QGenericRunnable.

    What exists
    -----------

    Every function of Qt's QRunnable::QGenericRunnable that has a ritual and
    that Python can call so far, 1 name in all: 'run'. None can be made from
    Python: one comes out of a function of another class that gives one back.
    The data members of Qt's QRunnable::QGenericRunnable that Python can read
    are attributes, 1 in all: 'runHelper'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRunnable::QGenericRunnable::~QGenericRunnable()': the
      destructor: Python never removes a C++ QRunnable::QGenericRunnable.

    What has no ritual
    ------------------

    1 of the 3 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QRunnable::QGenericRunnable is created at the first use, not by
      'QRunnable::QGenericRunnable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QRunnable::QGenericRunnable.
    - Each name of Qt's QRunnable::QGenericRunnable that has no cute function
      yet, '__init__', holds a function that raises 'NotImplementedError',
      and its docstring says why.
    """

    #  The classes Qt writes inside QRunnable::QGenericRunnable, each a class
    #  in here as in C++.

    class HelperBase(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QRunnable::QGenericRunnable::HelperBase: a plain
      Python object standing in front of one C++
      QRunnable::QGenericRunnable::HelperBase.

      C++ hands a QRunnable::QGenericRunnable::HelperBase around as a copy,
      so every C++ QRunnable::QGenericRunnable::HelperBase behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      Every function of Qt's QRunnable::QGenericRunnable::HelperBase that has
      a ritual and that Python can call so far, 2 names in all: 'run',
      'destroy'. It can be made from Python, in 2 ways; see '__init__'. The
      data members of Qt's QRunnable::QGenericRunnable::HelperBase that
      Python can read are attributes, 1 in all: 'fn'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRunnable::QGenericRunnable::HelperBase::~HelperBase()': the
        destructor: Python removes its C++
        QRunnable::QGenericRunnable::HelperBase by it, and has no other use
        for it.
      - Qt's 'writes the data member OpFn
        QRunnable::QGenericRunnable::HelperBase::fn': a data member of a type
        Python has no way to hand over yet.

      What to expect
      --------------

      - The C++ QRunnable::QGenericRunnable::HelperBase is created at the
        first use, not by 'QRunnable::QGenericRunnable::HelperBase(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QRunnable::QGenericRunnable::HelperBase back
        gives a copy the ritual made for Python, in a new cute
        QRunnable::QGenericRunnable::HelperBase.
      """

      #  The enums Qt writes inside QRunnable::QGenericRunnable::HelperBase,
      #  each a class in here as in C++, and the names Qt has for the
      #  combinations of its flags enums.

      class Op(CuteNum, scoped=True):
        """
        The enum 'QRunnable::QGenericRunnable::HelperBase::Op' of Qt, with
        the 2 names Qt gives in it. C++ keeps these names inside the enum, so
        the class that holds the enum does not have them.
        """

        Run = Kee[int](0)
        Destroy = Kee[int](1)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRunnable::QGenericRunnable::HelperBase'

      #  Qt's '~QRunnable::QGenericRunnable::HelperBase()'. Naming it makes
      #  this a value class: Python owns every C++
      #  QRunnable::QGenericRunnable::HelperBase behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN9QRunnable16QGenericRunnable10HelperBaseD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QRunnable::QGenericRunnable::HelperBase,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      fn = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @fn.GET
      def _getFn(self) -> Optional[int]:
        """
        Reads Qt's data member 'QRunnable::QGenericRunnable::HelperBase::OpFn
        QRunnable::QGenericRunnable::HelperBase::fn'.
        """
        #  reads the data member OpFn
        #      QRunnable::QGenericRunnable::HelperBase::fn
        return self.uglySide.call(
            'ritual_get_9QRunnable16QGenericRunnable10HelperBase2fn',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> HelperBase:
        """
        Gives a new QRunnable::QGenericRunnable::HelperBase made by Qt's copy
        constructor: a C++ QRunnable::QGenericRunnable::HelperBase of its
        own, which Python owns, holding what this one holds.
        """
        return QRunnable.QGenericRunnable.HelperBase(self)

      def __deepcopy__(self, memo: dict) -> HelperBase:
        """As '__copy__': C++ copies a QRunnable::QGenericRunnable::HelperBase whole."""
        return QRunnable.QGenericRunnable.HelperBase(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload(THIS)
      def __init__(
          self,
          other: QRunnable.QGenericRunnable.HelperBase,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QRunnable::QGenericRunnable::HelperBase::HelperBase(const
        QRunnable::QGenericRunnable::HelperBase &other)', which is called at
        the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrunnable-qgenericrunnable-helperbase.html

        Parameters
        ----------

        other : QRunnable.QGenericRunnable.HelperBase
          Passed on as a value: Qt reads the C++
          QRunnable::QGenericRunnable::HelperBase, which stays Python's own.
        """
        #  QRunnable::QGenericRunnable::HelperBase::HelperBase(const
        #      QRunnable::QGenericRunnable::HelperBase &other)
        self._noteCreation(
            QRunnable.QGenericRunnable.HelperBase, lambda: Rituals.callFrom(
                'QtCore',
                'ritual_ZN9QRunnable16QGenericRunnable10HelperBaseC1ERKS1_',
                self._valueOf(other),
            ))

      @overload(int)
      @overload(NoneType)
      def __init__(self, f: Optional[int]) -> None:
        """
        Notes what was given, for Qt's
        'QRunnable::QGenericRunnable::HelperBase::HelperBase(OpFn f)', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrunnable-qgenericrunnable-helperbase.html

        Parameters
        ----------

        f : Optional[int]
          The address of a 'void
          *(*)(QRunnable::QGenericRunnable::HelperBase::Op,
          QRunnable::QGenericRunnable::HelperBase *, void *)', which no cute
          class stands for, as a number: an int, passed on as it is. None is
          passed on as no address.
        """
        #  QRunnable::QGenericRunnable::HelperBase::HelperBase(OpFn f)
        self._noteCreation(
            QRunnable.QGenericRunnable.HelperBase, lambda: Rituals.callFrom(
                'QtCore',
                'ritual_ZN9QRunnable16QGenericRunnable10HelperBaseC1EPFPvNS'
                '1_2OpEPS1_S2_E',
                f,
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def run(self) -> None:
        """
        Calls Qt's 'void QRunnable::QGenericRunnable::HelperBase::run()'.

        Qt's own words:
        https://doc.qt.io/qt-6/qrunnable-qgenericrunnable-helperbase.html#run
        """
        #  void QRunnable::QGenericRunnable::HelperBase::run()
        self.uglySide.call(
            'ritual_ZN9QRunnable16QGenericRunnable10HelperBase3runEv',
        )

      def destroy(self) -> None:
        """
        Calls Qt's 'void QRunnable::QGenericRunnable::HelperBase::destroy()'.

        Qt's own words:
        https://doc.qt.io/qt-6/qrunnable-qgenericrunnable-helperbase.html
        """
        #  void QRunnable::QGenericRunnable::HelperBase::destroy()
        self.uglySide.call(
            'ritual_ZN9QRunnable16QGenericRunnable10HelperBase7destroyEv',
        )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRunnable::QGenericRunnable'

    #  A C++ QRunnable::QGenericRunnable Python makes is of a Cute++ class,
    #  in which Python can take functions over. This ritual hands one over;
    #  see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QRunnable_QGenericRunnable'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRunnable::QGenericRunnable, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    runHelper = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @runHelper.GET
    def _getRunHelper(self) -> Optional[HelperBase]:
      """
      Reads Qt's data member 'QRunnable::QGenericRunnable::HelperBase *
      QRunnable::QGenericRunnable::runHelper'.
      """
      #  reads the data member HelperBase *
      #      QRunnable::QGenericRunnable::runHelper
      address = self.uglySide.call(
          'ritual_get_9QRunnable16QGenericRunnable9runHelper',
      )
      return QRunnable.QGenericRunnable.HelperBase._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @runHelper.SET
    def _setRunHelper(self, value: HelperBase) -> None:
      """
      Writes Qt's data member 'QRunnable::QGenericRunnable::HelperBase *
      QRunnable::QGenericRunnable::runHelper'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QRunnable.QGenericRunnable.HelperBase, NoneType)):
        raise TypeException(
            'runHelper', value, QRunnable.QGenericRunnable.HelperBase, NoneType)
      #  writes the data member HelperBase *
      #      QRunnable::QGenericRunnable::runHelper
      self.uglySide.call(
          'ritual_set_9QRunnable16QGenericRunnable9runHelper',
          self._addressOf(value),
      )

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
      Qt's 'QRunnable::QGenericRunnable::QGenericRunnable': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QRunnable.QGenericRunnable.__init__' has no cute function yet. "
          "Qt's 'QRunnable::QGenericRunnable::QGenericRunnable': a "
          "template: a pattern and no single function.")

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

    def run(self) -> None:
      """
      Calls Qt's 'void QRunnable::QGenericRunnable::run()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qrunnable-qgenericrunnable.html#run
      """
      #  void QRunnable::QGenericRunnable::run()
      ritual = 'ritual_ZN9QRunnable16QGenericRunnable3runEv'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZN9QRunnable16QGenericRunnable3runEv'
      self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def warnNullCallable() -> Optional[QRunnable]:
    """
    Calls Qt's 'QRunnable *QRunnable::warnNullCallable()'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#warnNullCallable

    Returns
    -------

    Optional[QRunnable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRunnable *QRunnable::warnNullCallable()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QRunnable16warnNullCallableEv',
    )
    return QRunnable._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRunnable'

  #  A C++ QRunnable Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRunnable'

  #  The functions Qt calls itself that QRunnable is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'run': (
          ('_ZN9QRunnable3runEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRunnable, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_autoDelete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_autoDelete.GET
  def _getM_autoDelete(self) -> bool:
    """
    Reads Qt's data member 'bool QRunnable::m_autoDelete'.
    """
    #  reads the data member bool QRunnable::m_autoDelete
    return self._callAs('QRunnable', 'ritual_get_9QRunnable12m_autoDelete')

  def autoDelete(self) -> bool:
    """
    Calls Qt's 'bool QRunnable::autoDelete() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#autoDelete
    """
    #  bool QRunnable::autoDelete() const
    return self._callAs('QRunnable', 'ritual_ZNK9QRunnable10autoDeleteEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_autoDelete.SET
  def _setM_autoDelete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRunnable::m_autoDelete'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoDelete', value, bool)
    #  writes the data member bool QRunnable::m_autoDelete
    self._callAs('QRunnable', 'ritual_set_9QRunnable12m_autoDelete', value)

  @overload(bool)
  def setAutoDelete(self, autoDelete: bool) -> None:
    """
    Calls Qt's 'void QRunnable::setAutoDelete(bool autoDelete)'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#setAutoDelete

    Parameters
    ----------

    autoDelete : bool
      Passed on as it is.
    """
    #  void QRunnable::setAutoDelete(bool autoDelete)
    self._callAs(
        'QRunnable', 'ritual_ZN9QRunnable13setAutoDeleteEb', autoDelete,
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
    Notes what was given, for Qt's 'QRunnable::QRunnable()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#QRunnable
    """
    #  QRunnable::QRunnable()
    self._noteCreation(QRunnable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QRunnableC1Ev',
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

  @abstract
  def run(self) -> None:
    """
    Qt's 'void QRunnable::run()', an abstract method: a class built on
    QRunnable writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#run
    """

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QRunnable::create': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QRunnable.create' has no cute function yet. Qt's "
        "'QRunnable::create': a template: a pattern and no single function.")


#  Qt's 'QList<QRunnable *>': the list of QRunnable, which 'QList[QRunnable]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QRunnable.
QList.createSpecialization(
    QRunnable, 'address',
    make='ritual_list_make_QRunnable_ptr',
    add='ritual_list_add_QRunnable_ptr',
    size='ritual_list_size_QRunnable_ptr',
    at='ritual_list_at_QRunnable_ptr',
    drop='ritual_list_drop_QRunnable_ptr',
)
