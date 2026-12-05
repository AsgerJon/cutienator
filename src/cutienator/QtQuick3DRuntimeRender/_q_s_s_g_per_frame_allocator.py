"""
QSSGPerFrameAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgperframeallocator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGPerFrameAllocator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGPerFrameAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGPerFrameAllocator: a plain Python object standing
  in front of one C++ QSSGPerFrameAllocator.

  C++ hands a QSSGPerFrameAllocator around as a copy, so every C++
  QSSGPerFrameAllocator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGPerFrameAllocator that has a ritual and that
  Python can call so far, 2 names in all: 'allocate', 'reset'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGPerFrameAllocator that Python can read are attributes, 2 in all:
  'm_fastAllocator', 'm_largeAllocator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGPerFrameAllocator::~QSSGPerFrameAllocator()': the destructor:
    Python removes its C++ QSSGPerFrameAllocator by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGPerFrameAllocator is created at the first use, not by
    'QSSGPerFrameAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGPerFrameAllocator back gives a copy the ritual
    made for Python, in a new cute QSSGPerFrameAllocator.
  """

  #  The classes Qt writes inside QSSGPerFrameAllocator, each a class in here
  #  as in C++.

  class FastAllocator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGPerFrameAllocator::FastAllocator: a plain
    Python object standing in front of one C++
    QSSGPerFrameAllocator::FastAllocator.

    C++ hands a QSSGPerFrameAllocator::FastAllocator around as a copy, so
    every C++ QSSGPerFrameAllocator::FastAllocator behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGPerFrameAllocator::FastAllocator that has a
    ritual and that Python can call so far, 2 names in all: 'allocate',
    'reset'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSSGPerFrameAllocator::FastAllocator that Python can read
    are attributes, 3 in all: 'first', 'current', 'offset'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGPerFrameAllocator::FastAllocator::~FastAllocator()': the
      destructor: Python removes its C++ QSSGPerFrameAllocator::FastAllocator
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGPerFrameAllocator::FastAllocator is created at the first
      use, not by 'QSSGPerFrameAllocator::FastAllocator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGPerFrameAllocator::FastAllocator back gives a
      copy the ritual made for Python, in a new cute
      QSSGPerFrameAllocator::FastAllocator.
    """

    #  The classes Qt writes inside QSSGPerFrameAllocator::FastAllocator,
    #  each a class in here as in C++.

    class Slab(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSSGPerFrameAllocator::FastAllocator::Slab: a
      plain Python object standing in front of one C++
      QSSGPerFrameAllocator::FastAllocator::Slab.

      C++ hands a QSSGPerFrameAllocator::FastAllocator::Slab around as a
      copy, so every C++ QSSGPerFrameAllocator::FastAllocator::Slab behind a
      cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSSGPerFrameAllocator::FastAllocator::Slab yet. It
      can be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QSSGPerFrameAllocator::FastAllocator::Slab that Python can read
      are attributes, 1 in all: 'next'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGPerFrameAllocator::FastAllocator::Slab::Slab(const
        QSSGPerFrameAllocator::FastAllocator::Slab &other)': takes in Python
        what 'QSSGPerFrameAllocator::FastAllocator::Slab::Slab(Slab
        *previous)' takes.
      - Qt's 'QSSGPerFrameAllocator::FastAllocator::Slab::~Slab()': the
        destructor: Python removes its C++
        QSSGPerFrameAllocator::FastAllocator::Slab by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QSSGPerFrameAllocator::FastAllocator::Slab is created at the
        first use, not by 'QSSGPerFrameAllocator::FastAllocator::Slab(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSSGPerFrameAllocator::FastAllocator::Slab back
        gives a copy the ritual made for Python, in a new cute
        QSSGPerFrameAllocator::FastAllocator::Slab.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGPerFrameAllocator::FastAllocator::Slab'

      #  Qt's '~QSSGPerFrameAllocator::FastAllocator::Slab()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QSSGPerFrameAllocator::FastAllocator::Slab behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QSSGPerFrameAllocator::FastAllocator::Slab,
      #  each read and written by rituals of its own. A member that is a
      #  value of a class is read in place: what reading it gives stands for
      #  the member itself, so a change made through it changes this object,
      #  as in C++. One that cannot be changed has no function writing it,
      #  and writing it is refused.
      next = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @next.GET
      def _getNext(
          self,
      ) -> Optional[QSSGPerFrameAllocator.FastAllocator.Slab]:
        """
        Reads Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
        QSSGPerFrameAllocator::FastAllocator::Slab::next'.
        """
        #  reads the data member Slab *
        #      QSSGPerFrameAllocator::FastAllocator::Slab::next
        address = self.uglySide.call(
            'ritual_get_21QSSGPerFrameAllocator13FastAllocator4Slab4next',
        )
        return QSSGPerFrameAllocator.FastAllocator.Slab._cuteAt(address)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @next.SET
      def _setNext(
          self,
          value: QSSGPerFrameAllocator.FastAllocator.Slab,
      ) -> None:
        """
        Writes Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
        QSSGPerFrameAllocator::FastAllocator::Slab::next'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)):
          raise TypeException(
              'next', value, QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)
        #  writes the data member Slab *
        #      QSSGPerFrameAllocator::FastAllocator::Slab::next
        self.uglySide.call(
            'ritual_set_21QSSGPerFrameAllocator13FastAllocator4Slab4next',
            self._addressOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGPerFrameAllocator::FastAllocator::Slab::Slab()', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator-slab.html
        """
        #  QSSGPerFrameAllocator::FastAllocator::Slab::Slab()
        self._noteCreation(
            QSSGPerFrameAllocator.FastAllocator.Slab,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabC1Ev',
            ))

      @overload(THIS)
      @overload(NoneType)
      def __init__(
          self,
          previous: Optional[QSSGPerFrameAllocator.FastAllocator.Slab],
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSSGPerFrameAllocator::FastAllocator::Slab::Slab(Slab *previous)',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator-slab.html

        Parameters
        ----------

        previous : Optional[QSSGPerFrameAllocator.FastAllocator.Slab]
          Passed on as the address of its C++ object. None is passed on as no
          object.
        """
        #  QSSGPerFrameAllocator::FastAllocator::Slab::Slab(Slab *previous)
        self._noteCreation(
            QSSGPerFrameAllocator.FastAllocator.Slab,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGPerFrameAllocator13FastAllocator4SlabC1EPS1'
                '_',
                self._addressOf(previous),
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGPerFrameAllocator::FastAllocator'

    #  Qt's '~QSSGPerFrameAllocator::FastAllocator()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QSSGPerFrameAllocator::FastAllocator behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QSSGPerFrameAllocator13FastAllocatorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGPerFrameAllocator::FastAllocator, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    first = Field()
    current = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @first.GET
    def _getFirst(self) -> Optional[Slab]:
      """
      Reads Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
      QSSGPerFrameAllocator::FastAllocator::first'.
      """
      #  reads the data member Slab *
      #      QSSGPerFrameAllocator::FastAllocator::first
      address = self.uglySide.call(
          'ritual_get_21QSSGPerFrameAllocator13FastAllocator5first',
      )
      return QSSGPerFrameAllocator.FastAllocator.Slab._cuteAt(address)

    @current.GET
    def _getCurrent(self) -> Optional[Slab]:
      """
      Reads Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
      QSSGPerFrameAllocator::FastAllocator::current'.
      """
      #  reads the data member Slab *
      #      QSSGPerFrameAllocator::FastAllocator::current
      address = self.uglySide.call(
          'ritual_get_21QSSGPerFrameAllocator13FastAllocator7current',
      )
      return QSSGPerFrameAllocator.FastAllocator.Slab._cuteAt(address)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'size_t
      QSSGPerFrameAllocator::FastAllocator::offset'.
      """
      #  reads the data member size_t
      #      QSSGPerFrameAllocator::FastAllocator::offset
      return self.uglySide.call(
          'ritual_get_21QSSGPerFrameAllocator13FastAllocator6offset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @first.SET
    def _setFirst(self, value: Slab) -> None:
      """
      Writes Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
      QSSGPerFrameAllocator::FastAllocator::first'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)):
        raise TypeException(
            'first', value, QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)
      #  writes the data member Slab *
      #      QSSGPerFrameAllocator::FastAllocator::first
      self.uglySide.call(
          'ritual_set_21QSSGPerFrameAllocator13FastAllocator5first',
          self._addressOf(value),
      )

    @current.SET
    def _setCurrent(self, value: Slab) -> None:
      """
      Writes Qt's data member 'QSSGPerFrameAllocator::FastAllocator::Slab *
      QSSGPerFrameAllocator::FastAllocator::current'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)):
        raise TypeException(
            'current', value, QSSGPerFrameAllocator.FastAllocator.Slab, NoneType)
      #  writes the data member Slab *
      #      QSSGPerFrameAllocator::FastAllocator::current
      self.uglySide.call(
          'ritual_set_21QSSGPerFrameAllocator13FastAllocator7current',
          self._addressOf(value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t
      QSSGPerFrameAllocator::FastAllocator::offset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member size_t
      #      QSSGPerFrameAllocator::FastAllocator::offset
      self.uglySide.call(
          'ritual_set_21QSSGPerFrameAllocator13FastAllocator6offset', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FastAllocator:
      """
      Gives a new QSSGPerFrameAllocator::FastAllocator made by Qt's copy
      constructor: a C++ QSSGPerFrameAllocator::FastAllocator of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGPerFrameAllocator.FastAllocator(self)

    def __deepcopy__(self, memo: dict) -> FastAllocator:
      """As '__copy__': C++ copies a QSSGPerFrameAllocator::FastAllocator whole."""
      return QSSGPerFrameAllocator.FastAllocator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGPerFrameAllocator::FastAllocator::FastAllocator()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator.html
      """
      #  QSSGPerFrameAllocator::FastAllocator::FastAllocator()
      self._noteCreation(
          QSSGPerFrameAllocator.FastAllocator, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGPerFrameAllocator13FastAllocatorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGPerFrameAllocator.FastAllocator) -> None:
      """
      Notes what was given, for Qt's
      'QSSGPerFrameAllocator::FastAllocator::FastAllocator(const
      QSSGPerFrameAllocator::FastAllocator &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator.html

      Parameters
      ----------

      other : QSSGPerFrameAllocator.FastAllocator
        Passed on as a value: Qt reads the C++
        QSSGPerFrameAllocator::FastAllocator, which stays Python's own.
      """
      #  QSSGPerFrameAllocator::FastAllocator::FastAllocator(const
      #      QSSGPerFrameAllocator::FastAllocator &other)
      self._noteCreation(
          QSSGPerFrameAllocator.FastAllocator, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGPerFrameAllocator13FastAllocatorC1ERKS0_',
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

    @overload(int)
    def allocate(self, size: int) -> Optional[int]:
      """
      Calls Qt's 'void *QSSGPerFrameAllocator::FastAllocator::allocate(size_t
      size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator.html

      Parameters
      ----------

      size : int
        Passed on as it is.

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QSSGPerFrameAllocator::FastAllocator::allocate(size_t size)
      return self.uglySide.call(
          'ritual_ZN21QSSGPerFrameAllocator13FastAllocator8allocateEm', size,
      )

    def reset(self) -> None:
      """
      Calls Qt's 'void QSSGPerFrameAllocator::FastAllocator::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-fastallocator.html#reset
      """
      #  void QSSGPerFrameAllocator::FastAllocator::reset()
      self.uglySide.call(
          'ritual_ZN21QSSGPerFrameAllocator13FastAllocator5resetEv',
      )

  class LargeAllocator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGPerFrameAllocator::LargeAllocator: a plain
    Python object standing in front of one C++
    QSSGPerFrameAllocator::LargeAllocator.

    C++ hands a QSSGPerFrameAllocator::LargeAllocator around as a copy, so
    every C++ QSSGPerFrameAllocator::LargeAllocator behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGPerFrameAllocator::LargeAllocator that has a
    ritual and that Python can call so far, 2 names in all: 'deallocateAll',
    'allocate'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QSSGPerFrameAllocator::LargeAllocator that Python
    can read are attributes, 1 in all: 'current'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGPerFrameAllocator::LargeAllocator::~LargeAllocator()': the
      destructor: Python removes its C++
      QSSGPerFrameAllocator::LargeAllocator by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGPerFrameAllocator::LargeAllocator is created at the first
      use, not by 'QSSGPerFrameAllocator::LargeAllocator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGPerFrameAllocator::LargeAllocator back gives a
      copy the ritual made for Python, in a new cute
      QSSGPerFrameAllocator::LargeAllocator.
    """

    #  The classes Qt writes inside QSSGPerFrameAllocator::LargeAllocator,
    #  each a class in here as in C++.

    class Slab(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QSSGPerFrameAllocator::LargeAllocator::Slab: a
      plain Python object standing in front of one C++
      QSSGPerFrameAllocator::LargeAllocator::Slab.

      C++ hands a QSSGPerFrameAllocator::LargeAllocator::Slab around as a
      copy, so every C++ QSSGPerFrameAllocator::LargeAllocator::Slab behind a
      cute one is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QSSGPerFrameAllocator::LargeAllocator::Slab yet. It
      can be made from Python, in 2 ways; see '__init__'. The data members of
      Qt's QSSGPerFrameAllocator::LargeAllocator::Slab that Python can read
      are attributes, 1 in all: 'next'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QSSGPerFrameAllocator::LargeAllocator::Slab::~Slab()': the
        destructor: Python removes its C++
        QSSGPerFrameAllocator::LargeAllocator::Slab by it, and has no other
        use for it.

      What to expect
      --------------

      - The C++ QSSGPerFrameAllocator::LargeAllocator::Slab is created at the
        first use, not by 'QSSGPerFrameAllocator::LargeAllocator::Slab(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QSSGPerFrameAllocator::LargeAllocator::Slab back
        gives a copy the ritual made for Python, in a new cute
        QSSGPerFrameAllocator::LargeAllocator::Slab.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QSSGPerFrameAllocator::LargeAllocator::Slab'

      #  Qt's '~QSSGPerFrameAllocator::LargeAllocator::Slab()'. Naming it
      #  makes this a value class: Python owns every C++
      #  QSSGPerFrameAllocator::LargeAllocator::Slab behind a cute one, and
      #  removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN21QSSGPerFrameAllocator14LargeAllocator4SlabD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QSSGPerFrameAllocator::LargeAllocator::Slab, each read and written
      #  by rituals of its own. A member that is a value of a class is read
      #  in place: what reading it gives stands for the member itself, so a
      #  change made through it changes this object, as in C++. One that
      #  cannot be changed has no function writing it, and writing it is
      #  refused.
      next = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @next.GET
      def _getNext(
          self,
      ) -> Optional[QSSGPerFrameAllocator.LargeAllocator.Slab]:
        """
        Reads Qt's data member 'QSSGPerFrameAllocator::LargeAllocator::Slab *
        QSSGPerFrameAllocator::LargeAllocator::Slab::next'.
        """
        #  reads the data member Slab *
        #      QSSGPerFrameAllocator::LargeAllocator::Slab::next
        address = self.uglySide.call(
            'ritual_get_21QSSGPerFrameAllocator14LargeAllocator4Slab4next',
        )
        return QSSGPerFrameAllocator.LargeAllocator.Slab._cuteAt(address)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @next.SET
      def _setNext(
          self,
          value: QSSGPerFrameAllocator.LargeAllocator.Slab,
      ) -> None:
        """
        Writes Qt's data member 'QSSGPerFrameAllocator::LargeAllocator::Slab
        * QSSGPerFrameAllocator::LargeAllocator::Slab::next'. Anything but
        what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (QSSGPerFrameAllocator.LargeAllocator.Slab, NoneType)):
          raise TypeException(
              'next', value, QSSGPerFrameAllocator.LargeAllocator.Slab, NoneType)
        #  writes the data member Slab *
        #      QSSGPerFrameAllocator::LargeAllocator::Slab::next
        self.uglySide.call(
            'ritual_set_21QSSGPerFrameAllocator14LargeAllocator4Slab4next',
            self._addressOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Slab:
        """
        Gives a new QSSGPerFrameAllocator::LargeAllocator::Slab made by Qt's
        copy constructor: a C++ QSSGPerFrameAllocator::LargeAllocator::Slab
        of its own, which Python owns, holding what this one holds.
        """
        return QSSGPerFrameAllocator.LargeAllocator.Slab(self)

      def __deepcopy__(self, memo: dict) -> Slab:
        """As '__copy__': C++ copies a QSSGPerFrameAllocator::LargeAllocator::Slab whole."""
        return QSSGPerFrameAllocator.LargeAllocator.Slab(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QSSGPerFrameAllocator::LargeAllocator::Slab::Slab()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator-slab.html
        """
        #  QSSGPerFrameAllocator::LargeAllocator::Slab::Slab()
        self._noteCreation(
            QSSGPerFrameAllocator.LargeAllocator.Slab,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGPerFrameAllocator14LargeAllocator4SlabC1Ev',
            ))

      @overload(THIS)
      def __init__(
          self,
          other: QSSGPerFrameAllocator.LargeAllocator.Slab,
      ) -> None:
        """
        Notes what was given, for Qt's
        'QSSGPerFrameAllocator::LargeAllocator::Slab::Slab(const
        QSSGPerFrameAllocator::LargeAllocator::Slab &other)', which is called
        at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator-slab.html

        Parameters
        ----------

        other : QSSGPerFrameAllocator.LargeAllocator.Slab
          Passed on as a value: Qt reads the C++
          QSSGPerFrameAllocator::LargeAllocator::Slab, which stays Python's
          own.
        """
        #  QSSGPerFrameAllocator::LargeAllocator::Slab::Slab(const
        #      QSSGPerFrameAllocator::LargeAllocator::Slab &other)
        self._noteCreation(
            QSSGPerFrameAllocator.LargeAllocator.Slab,
            lambda: Rituals.callFrom(
                'QtQuick3DRuntimeRender',
                'ritual_ZN21QSSGPerFrameAllocator14LargeAllocator4SlabC1ERK'
                'S1_',
                self._valueOf(other),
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGPerFrameAllocator::LargeAllocator'

    #  Qt's '~QSSGPerFrameAllocator::LargeAllocator()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGPerFrameAllocator::LargeAllocator behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QSSGPerFrameAllocator14LargeAllocatorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGPerFrameAllocator::LargeAllocator, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    current = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @current.GET
    def _getCurrent(self) -> Optional[Slab]:
      """
      Reads Qt's data member 'QSSGPerFrameAllocator::LargeAllocator::Slab *
      QSSGPerFrameAllocator::LargeAllocator::current'.
      """
      #  reads the data member Slab *
      #      QSSGPerFrameAllocator::LargeAllocator::current
      address = self.uglySide.call(
          'ritual_get_21QSSGPerFrameAllocator14LargeAllocator7current',
      )
      return QSSGPerFrameAllocator.LargeAllocator.Slab._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @current.SET
    def _setCurrent(self, value: Slab) -> None:
      """
      Writes Qt's data member 'QSSGPerFrameAllocator::LargeAllocator::Slab *
      QSSGPerFrameAllocator::LargeAllocator::current'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QSSGPerFrameAllocator.LargeAllocator.Slab, NoneType)):
        raise TypeException(
            'current', value, QSSGPerFrameAllocator.LargeAllocator.Slab, NoneType)
      #  writes the data member Slab *
      #      QSSGPerFrameAllocator::LargeAllocator::current
      self.uglySide.call(
          'ritual_set_21QSSGPerFrameAllocator14LargeAllocator7current',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LargeAllocator:
      """
      Gives a new QSSGPerFrameAllocator::LargeAllocator made by Qt's copy
      constructor: a C++ QSSGPerFrameAllocator::LargeAllocator of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGPerFrameAllocator.LargeAllocator(self)

    def __deepcopy__(self, memo: dict) -> LargeAllocator:
      """As '__copy__': C++ copies a QSSGPerFrameAllocator::LargeAllocator whole."""
      return QSSGPerFrameAllocator.LargeAllocator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGPerFrameAllocator::LargeAllocator::LargeAllocator()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator.html
      """
      #  QSSGPerFrameAllocator::LargeAllocator::LargeAllocator()
      self._noteCreation(
          QSSGPerFrameAllocator.LargeAllocator, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGPerFrameAllocator14LargeAllocatorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGPerFrameAllocator.LargeAllocator) -> None:
      """
      Notes what was given, for Qt's
      'QSSGPerFrameAllocator::LargeAllocator::LargeAllocator(const
      QSSGPerFrameAllocator::LargeAllocator &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator.html

      Parameters
      ----------

      other : QSSGPerFrameAllocator.LargeAllocator
        Passed on as a value: Qt reads the C++
        QSSGPerFrameAllocator::LargeAllocator, which stays Python's own.
      """
      #  QSSGPerFrameAllocator::LargeAllocator::LargeAllocator(const
      #      QSSGPerFrameAllocator::LargeAllocator &other)
      self._noteCreation(
          QSSGPerFrameAllocator.LargeAllocator, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN21QSSGPerFrameAllocator14LargeAllocatorC1ERKS0_',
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

    def deallocateAll(self) -> None:
      """
      Calls Qt's 'void
      QSSGPerFrameAllocator::LargeAllocator::deallocateAll()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator.html
      """
      #  void QSSGPerFrameAllocator::LargeAllocator::deallocateAll()
      self.uglySide.call(
          'ritual_ZN21QSSGPerFrameAllocator14LargeAllocator13deallocateAllE'
          'v',
      )

    @overload(int)
    def allocate(self, size: int) -> Optional[int]:
      """
      Calls Qt's 'void
      *QSSGPerFrameAllocator::LargeAllocator::allocate(size_t size)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgperframeallocator-largeallocator.html

      Parameters
      ----------

      size : int
        Passed on as it is.

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QSSGPerFrameAllocator::LargeAllocator::allocate(size_t size)
      return self.uglySide.call(
          'ritual_ZN21QSSGPerFrameAllocator14LargeAllocator8allocateEm',
          size,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGPerFrameAllocator'

  #  Qt's '~QSSGPerFrameAllocator()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGPerFrameAllocator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSSGPerFrameAllocatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGPerFrameAllocator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_fastAllocator = Field()
  m_largeAllocator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fastAllocator.GET
  def _getM_fastAllocator(self) -> FastAllocator:
    """
    Reads Qt's data member 'QSSGPerFrameAllocator::FastAllocator
    QSSGPerFrameAllocator::m_fastAllocator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGPerFrameAllocator. It keeps this object alive while it is held.
    """
    #  reads the data member FastAllocator
    #      QSSGPerFrameAllocator::m_fastAllocator
    address = self.uglySide.call(
        'ritual_get_21QSSGPerFrameAllocator15m_fastAllocator',
    )
    return QSSGPerFrameAllocator.FastAllocator._cuteInside(address, self)

  @m_largeAllocator.GET
  def _getM_largeAllocator(self) -> LargeAllocator:
    """
    Reads Qt's data member 'QSSGPerFrameAllocator::LargeAllocator
    QSSGPerFrameAllocator::m_largeAllocator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGPerFrameAllocator. It keeps this object alive while it is held.
    """
    #  reads the data member LargeAllocator
    #      QSSGPerFrameAllocator::m_largeAllocator
    address = self.uglySide.call(
        'ritual_get_21QSSGPerFrameAllocator16m_largeAllocator',
    )
    return QSSGPerFrameAllocator.LargeAllocator._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fastAllocator.SET
  def _setM_fastAllocator(self, value: FastAllocator) -> None:
    """
    Writes Qt's data member 'QSSGPerFrameAllocator::FastAllocator
    QSSGPerFrameAllocator::m_fastAllocator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGPerFrameAllocator.FastAllocator):
      raise TypeException(
          'm_fastAllocator', value, QSSGPerFrameAllocator.FastAllocator)
    #  writes the data member FastAllocator
    #      QSSGPerFrameAllocator::m_fastAllocator
    self.uglySide.call(
        'ritual_set_21QSSGPerFrameAllocator15m_fastAllocator',
        self._valueOf(value),
    )

  @m_largeAllocator.SET
  def _setM_largeAllocator(self, value: LargeAllocator) -> None:
    """
    Writes Qt's data member 'QSSGPerFrameAllocator::LargeAllocator
    QSSGPerFrameAllocator::m_largeAllocator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGPerFrameAllocator.LargeAllocator):
      raise TypeException(
          'm_largeAllocator', value, QSSGPerFrameAllocator.LargeAllocator)
    #  writes the data member LargeAllocator
    #      QSSGPerFrameAllocator::m_largeAllocator
    self.uglySide.call(
        'ritual_set_21QSSGPerFrameAllocator16m_largeAllocator',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGPerFrameAllocator:
    """
    Gives a new QSSGPerFrameAllocator made by Qt's copy constructor: a C++
    QSSGPerFrameAllocator of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGPerFrameAllocator(self)

  def __deepcopy__(self, memo: dict) -> QSSGPerFrameAllocator:
    """As '__copy__': C++ copies a QSSGPerFrameAllocator whole."""
    return QSSGPerFrameAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPerFrameAllocator::QSSGPerFrameAllocator()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgperframeallocator.html#QSSGPerFrameAllocator
    """
    #  QSSGPerFrameAllocator::QSSGPerFrameAllocator()
    self._noteCreation(QSSGPerFrameAllocator, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGPerFrameAllocatorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGPerFrameAllocator) -> None:
    """
    Notes what was given, for Qt's
    'QSSGPerFrameAllocator::QSSGPerFrameAllocator(const QSSGPerFrameAllocator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgperframeallocator.html#QSSGPerFrameAllocator

    Parameters
    ----------

    other : QSSGPerFrameAllocator
      Passed on as a value: Qt reads the C++ QSSGPerFrameAllocator, which
      stays Python's own.
    """
    #  QSSGPerFrameAllocator::QSSGPerFrameAllocator(const
    #      QSSGPerFrameAllocator &other)
    self._noteCreation(QSSGPerFrameAllocator, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN21QSSGPerFrameAllocatorC1ERKS_',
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

  @overload(int)
  def allocate(self, size: int) -> Optional[int]:
    """
    Calls Qt's 'void *QSSGPerFrameAllocator::allocate(size_t size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgperframeallocator.html#allocate

    Parameters
    ----------

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QSSGPerFrameAllocator::allocate(size_t size)
    return self.uglySide.call(
        'ritual_ZN21QSSGPerFrameAllocator8allocateEm', size,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGPerFrameAllocator::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgperframeallocator.html#reset
    """
    #  void QSSGPerFrameAllocator::reset()
    self.uglySide.call('ritual_ZN21QSSGPerFrameAllocator5resetEv')
