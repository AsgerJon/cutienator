"""
Qt3DAnimation::QChannelComponent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/qchannelcomponent.h, Qt 6.12.0. Changes made here are lost,
#  save '__doc__', '__getitem__', '__iter__', '__reversed__',
#  'const_reverse_iterator', 'crbegin', 'crend', 'rbegin', 'rend', written by
#  hand on 2026-12-12 (the four reverse ones first on 2026-12-05), and
#  'insertKeyFrame', 'removeKeyFrame', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, Never, Optional


class QChannelComponent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QChannelComponent: a plain Python
  object standing in front of one C++ Qt3DAnimation::QChannelComponent.

  C++ hands a Qt3DAnimation::QChannelComponent around as a copy, so every C++
  Qt3DAnimation::QChannelComponent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QChannelComponent that has a ritual
  and that Python can call so far, 20 names in all: 'setName', 'name',
  'keyFrameCount', 'appendKeyFrame', 'insertKeyFrame', 'removeKeyFrame',
  'clearKeyFrames', 'begin', 'cbegin', 'end', 'cend', 'rbegin', 'crbegin',
  'rend', 'crend', '__eq__', '__ne__', '__getitem__', '__iter__',
  '__reversed__'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QChannelComponent
    &Qt3DAnimation::QChannelComponent::operator=(const QChannelComponent
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'Qt3DAnimation::QChannelComponent::~QChannelComponent()': the
    destructor: Python removes its C++ Qt3DAnimation::QChannelComponent by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QChannelComponent is created at the first use, not
    by 'Qt3DAnimation::QChannelComponent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QChannelComponent back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QChannelComponent.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand
    (2026-12-12): each gives a cute
    'QChannelComponent.const_reverse_iterator', C++'s
    'std::reverse_iterator<const QKeyFrame *>', with C++'s operators on
    rituals written by hand: 'it[n]' giving a copy of a key frame, 'it + n',
    'it - other', 'it += 1' as C++'s '++it', the comparisons, and 'for frame
    in it'. It holds the QChannelComponent.
  - 'component[index]' gives a copy of the key frame at a place, as C++ reads
    it through 'begin()', 'begin()[index]'; a place below 0 counts from the
    end, and one the component does not have is refused with 'IndexError'
    before C++. 'for x in component' and 'reversed(component)' go through
    them, by hand (2026-12-12).
  """

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DAnimation::QChannelComponent::const_reverse_iterator, C++'s
    'std::reverse_iterator<const QKeyFrame *>': a plain Python object
    standing in front of one, which stands at a key frame of a
    QChannelComponent and goes from the last key frame to the first.
    'rbegin', 'crbegin', 'rend' and 'crend' give it. Written by hand on
    2026-12-12, on rituals written by hand, each one operator C++ writes on
    such an iterator; no class run writes it.

    A C++ QChannelComponent::const_reverse_iterator behind a cute one is
    Python's own, made for it by a ritual: it is removed, by the ritual named
    in '__delete_ritual__', when the cute object goes. It holds the
    QChannelComponent that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': a copy of the key frame 'n' steps on, towards
      the first; 'it[0]' is C++'s '*it', a copy of the key frame it stands
      at. A cute QKeyFrame, as 'component[index]' gives one.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or back;
      'it += n' and 'it -= n' step this one, so C++'s '++it' is 'it += 1' and
      '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it' stands,
      so 'component.crend() - component.crbegin()' is the count of key
      frames.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <= other'
      and 'it >= other', as C++ compares them: 'it < other' where 'it' stands
      before 'other' on the way from the last key frame to the first.
    - 'for frame in it': a copy of each key frame from the one it stands at
      to the first, as C++'s 'for (; it != component.crend(); ++it)' reads
      them; the iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QChannelComponent gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the QChannelComponent it came from, by
      the place of a key frame: after a change of that QChannelComponent it
      reads what stands there then, or raises 'IndexError' where nothing
      does. Walk it before changing the QChannelComponent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for is
    #  'Qt3DAnimation::QChannelComponent::const_reverse_iterator'. Its
    #  '__qt_class__' says so once the table of late names of Qt3DAnimation,
    #  '__late_names__', holds 'QChannelComponent.const_reverse_iterator':
    #  MetaCute refuses a class whose body names a class of Qt the table does
    #  not know.

    #  The ritual removing a C++ QChannelComponent::const_reverse_iterator a
    #  ritual made for Python. Naming it makes Python own every one behind a
    #  cute one.
    __delete_ritual__ = (
        'ritual_drop_Qt3DAnimation_QChannelComponent__Qt3DAnimation_QChannel'
        'Component_const_reverse_iterator')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __getitem__(self, n: int) -> Qt3DAnimation.QKeyFrame:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'Qt3DAnimation::QChannelComponent::const_reverse_iterator',
      by a ritual written by hand: a copy of the key frame 'n' steps on from
      where the iterator stands, towards the first; 'it[0]' is the one it
      stands at, C++'s '*it'. A step past the key frames is refused, which
      C++ does not look at.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      Qt3DAnimation.QKeyFrame
        A new cute QKeyFrame around a copy of the key frame. Python owns it,
        and a change made to it leaves the QChannelComponent as it is.

      Raises
      ------

      IndexError
        There is none there: the step goes past the last or before the first,
        or the QChannelComponent has changed since.

      TypeError
        The iterator holds no QChannelComponent: no function of one gave it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QChannelComponent):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so what it
        steps on is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QChannelComponent').split()))
      count = QChannelComponent.keyFrameCount(owner)
      place = self - owner.crbegin() + n
      if not 0 <= place < count:
        infoSpec = """The QChannelComponent holds %d key frames, and
        %d steps on from this iterator there is none."""
        raise IndexError(' '.join((infoSpec % (count, n)).split()))
      address = self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_at', n,
      )
      return Qt3DAnimation.QKeyFrame._cuteOwning(address)

    @overload(THIS)
    def __eq__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same key frame.

      Parameters
      ----------

      other : QChannelComponent.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_equal',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QChannelComponent.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_equal',
          self._valueOf(other),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __lt__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other' on
      the way from the last key frame to the first, which is C++'s 'x - y <
      0': on the ritual of '__sub__'.
      """
      return self - other < 0

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __gt__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other' on
      the way from the last key frame to the first, which is C++'s 'x - y >
      0': on the ritual of '__sub__'.
      """
      return self - other > 0

    @overload.fallback
    def __gt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __le__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator<=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y <= 0': on the ritual of
      '__sub__'.
      """
      return self - other <= 0

    @overload.fallback
    def __le__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ge__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator>=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s 'x - y >= 0': on the ritual of
      '__sub__'.
      """
      return self - other >= 0

    @overload.fallback
    def __ge__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __add__(self, n: int) -> QChannelComponent.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      reverse_iterator::operator+(difference_type n) const', by a ritual
      written by hand: a new iterator 'n' steps on, towards the first key
      frame, back with 'n' below 0. It holds the QChannelComponent this one
      holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QChannelComponent.const_reverse_iterator
        A new cute QChannelComponent::const_reverse_iterator around the one
        the ritual made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_plus', n,
      )
      made = QChannelComponent.const_reverse_iterator._cuteOwning(address)
      made._standOn(*(self.__stands_on__ or ()))
      return made

    @overload.fallback
    def __add__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __radd__(self, n: int) -> QChannelComponent.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator operator+(difference_type n, const
      reverse_iterator &x)', which is C++'s 'x + n': as '__add__'.
      """
      return self + n

    @overload.fallback
    def __radd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __sub__(
        self,
        other: QChannelComponent.const_reverse_iterator,
    ) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QChannelComponent.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QChannelComponent.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator reverse_iterator::operator-(
      difference_type n) const', which is C++'s 'x + -n': as '__add__'.
      """
      return self + -n

    @overload.fallback
    def __sub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __iadd__(self, n: int) -> QChannelComponent.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      &reverse_iterator::operator+=(difference_type n)', by a ritual written
      by hand: this iterator steps 'n' on, towards the first key frame, back
      with 'n' below 0; C++'s '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_step', n,
      )
      return self

    @overload.fallback
    def __iadd__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(int)
    def __isub__(self, n: int) -> QChannelComponent.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator &reverse_iterator::operator-=(
      difference_type n)', which is C++'s 'x += -n': on the ritual of
      '__iadd__'; C++'s '--it' is 'it -= 1'.

      Parameters
      ----------

      n : int
        Passed on as its negative.
      """
      #  reverse_iterator &reverse_iterator::operator-=(difference_type n)
      self.uglySide.call(
          'ritual_cute_channel_component_reverse_iterator_step', -n,
      )
      return self

    @overload.fallback
    def __isub__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    def __iter__(self) -> Iterator[Qt3DAnimation.QKeyFrame]:
      """
      Gives a copy of each key frame from the one this iterator stands at to
      the first of the QChannelComponent, as C++'s 'for (; it != x.crend();
      ++it)' reads them, as 'for frame in x.rbegin()'. Written by hand:
      '__sub__' counts the steps to 'crend()' of the QChannelComponent the
      iterator holds, once, and '__getitem__' reads each; the iterator itself
      stays where it stands. As in C++, the QChannelComponent must not change
      while the walk goes on.

      Returns
      -------

      Iterator[Qt3DAnimation.QKeyFrame]
        A copy of each key frame, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QChannelComponent: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QChannelComponent):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QChannelComponent').split()))
      count = owner.crend() - self

      def walk() -> Iterator[Qt3DAnimation.QKeyFrame]:
        """Reads each, from where the iterator stands."""
        for n in range(count):
          yield self[n]

      return walk()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  __qt_class__ = 'Qt3DAnimation::QChannelComponent'

  #  Qt's '~Qt3DAnimation::QChannelComponent()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DAnimation::QChannelComponent behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation17QChannelComponentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DAnimation::QChannelComponent::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::QChannelComponent::name() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent4nameEv',
    )

  def keyFrameCount(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::QChannelComponent::keyFrameCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#keyFrameCount
    """
    #  int Qt3DAnimation::QChannelComponent::keyFrameCount() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent13keyFrameCountEv',
    )

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannelComponent::begin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QChannelComponent::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannelComponent::begin() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent5beginEv',
    )

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannelComponent::cbegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QChannelComponent::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannelComponent::cbegin() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent6cbeginEv',
    )

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannelComponent::end()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QChannelComponent::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannelComponent::end() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent3endEv',
    )

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannelComponent::cend()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QChannelComponent::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannelComponent::cend() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent4cendEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannelComponent::setName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::QChannelComponent::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation17QChannelComponent7setNameERK7QString',
        name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChannelComponent:
    """
    Gives a new Qt3DAnimation::QChannelComponent made by Qt's copy
    constructor: a C++ Qt3DAnimation::QChannelComponent of its own, which
    Python owns, holding what this one holds.
    """
    return QChannelComponent(self)

  def __deepcopy__(self, memo: dict) -> QChannelComponent:
    """As '__copy__': C++ copies a Qt3DAnimation::QChannelComponent whole."""
    return QChannelComponent(self)

  def __getitem__(self, index: int) -> Qt3DAnimation.QKeyFrame:
    """
    Gives a copy of the key frame at a place, as C++ reads it through
    'begin()', Qt's 'const_iterator' to the first of the 'keyFrameCount()'
    key frames, which Qt keeps one after another: 'component.begin()[index]'
    in C++ is 'component[index]' here. A place below 0 counts from the end,
    as in a list of Python. Written by hand on 2026-12-12, on the ritual
    'ritual_cute_channel_component_key_frame_at' written by hand.

    Parameters
    ----------

    index : int
      The place of the key frame.

    Returns
    -------

    Qt3DAnimation.QKeyFrame
      A new cute QKeyFrame around a copy of it, which Python owns. A change
      made to it leaves the component as it is, as a copy does in C++.

    Raises
    ------

    TypeException
      'index' is no 'int'.

    IndexError
      The component has no key frame at the place. C++ would read past the
      key frames for such a place, so it is refused here, before C++.
    """
    if isinstance(index, bool) or not isinstance(index, int):
      raise TypeException('index', index, int)
    count = self.keyFrameCount()
    place = index + count if index < 0 else index
    if not 0 <= place < count:
      infoSpec = """The QChannelComponent holds %d key frames and none
      at the place %d."""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    address = self.uglySide.call(
        'ritual_cute_channel_component_key_frame_at', place)
    return Qt3DAnimation.QKeyFrame._cuteOwning(address)

  def __iter__(self) -> Iterator[Qt3DAnimation.QKeyFrame]:
    """
    Gives a copy of each key frame in turn, as '__getitem__' gives it, from
    the first up to the count 'keyFrameCount' gives. Qt goes through them by
    'begin()' and 'end()': this does the same in Python. Written by hand on
    2026-12-12.
    """
    for index in range(self.keyFrameCount()):
      yield self[index]

  def __reversed__(self) -> Iterator[Qt3DAnimation.QKeyFrame]:
    """
    Gives a copy of each key frame in turn, as '__getitem__' gives it, from
    the last down to the first: what Qt's 'rbegin()' walks to 'rend()', and
    what 'for frame in component.rbegin()' gives. Written by hand on
    2026-12-12.
    """
    for index in range(self.keyFrameCount() - 1, -1, -1):
      yield self[index]

  @overload(THIS)
  def __eq__(self, a1: QChannelComponent) -> bool:
    """
    Calls Qt's 'bool operator==(const QChannelComponent &a0, const
    QChannelComponent &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#operator==

    Parameters
    ----------

    a1 : QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.
    """
    #  bool operator==(const QChannelComponent &a0, const QChannelComponent
    #      &a1)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimationeqERKNS_17QChannelComponentES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, a1: QChannelComponent) -> bool:
    """
    Calls Qt's 'bool operator!=(const QChannelComponent &a0, const
    QChannelComponent &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#operator!=

    Parameters
    ----------

    a1 : QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.
    """
    #  bool operator!=(const QChannelComponent &a0, const QChannelComponent
    #      &a1)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimationneERKNS_17QChannelComponentES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a1),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelComponent::QChannelComponent()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html
    """
    #  Qt3DAnimation::QChannelComponent::QChannelComponent()
    self._noteCreation(QChannelComponent, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation17QChannelComponentC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelComponent::QChannelComponent(const QString
    &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DAnimation::QChannelComponent::QChannelComponent(const QString
    #      &name)
    self._noteCreation(QChannelComponent, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation17QChannelComponentC1ERK7QString',
        name,
    ))

  @overload(THIS)
  def __init__(self, a0: QChannelComponent) -> None:
    """
    Calls Qt's 'Qt3DAnimation::QChannelComponent::QChannelComponent(const
    QChannelComponent &a0)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html

    Parameters
    ----------

    a0 : QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.
    """
    #  Qt3DAnimation::QChannelComponent::QChannelComponent(const
    #      QChannelComponent &a0)
    self._noteCreation(QChannelComponent, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation17QChannelComponentC1ERKS0_',
        self._valueOf(a0),
    ))
    self._getUglySide()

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

  @overload(WAIT['Qt3DAnimation.QKeyFrame'])
  def appendKeyFrame(self, kf: Qt3DAnimation.QKeyFrame) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannelComponent::appendKeyFrame(const
    QKeyFrame &kf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html

    Parameters
    ----------

    kf : Qt3DAnimation.QKeyFrame
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QKeyFrame, which
      stays Python's own.
    """
    #  void Qt3DAnimation::QChannelComponent::appendKeyFrame(const QKeyFrame
    #      &kf)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation17QChannelComponent14appendKeyFrameERKNS_9'
        'QKeyFrameE',
        self._valueOf(kf),
    )

  @overload(int, WAIT['Qt3DAnimation.QKeyFrame'])
  def insertKeyFrame(self, index: int, kf: Qt3DAnimation.QKeyFrame) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannelComponent::insertKeyFrame(int
    index, const QKeyFrame &kf)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    kf : Qt3DAnimation.QKeyFrame
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QKeyFrame, which
      stays Python's own.

    Raises
    ------

    IndexError
      There is no such place, and it is not the one behind the last.
    """
    #  void Qt3DAnimation::QChannelComponent::insertKeyFrame(int index, const
    #      QKeyFrame &kf)
    count = QChannelComponent.keyFrameCount(self)
    if not 0 <= index <= count:
      infoSpec = """a QChannelComponent of %d key frames
      has no place %d to put one at"""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation17QChannelComponent14insertKeyFrameEiRKNS_'
        '9QKeyFrameE',
        index, self._valueOf(kf),
    )

  @overload(int)
  def removeKeyFrame(self, index: int) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannelComponent::removeKeyFrame(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such place.
    """
    #  void Qt3DAnimation::QChannelComponent::removeKeyFrame(int index)
    self._placeAt(index, QChannelComponent.keyFrameCount(self))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation17QChannelComponent14removeKeyFrameEi',
        index,
    )

  def clearKeyFrames(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannelComponent::clearKeyFrames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html
    """
    #  void Qt3DAnimation::QChannelComponent::clearKeyFrames()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation17QChannelComponent14clearKeyFramesEv',
    )

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QChannelComponent::crbegin() const': an iterator standing
    at the last key frame, going towards the first, which 'for frame in
    component.crbegin()' walks. The same as 'rbegin()' gives, as in Qt.
    Written by hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QKeyFrame *>', is the cute
    QChannelComponent.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QChannelComponent::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QChannelComponent.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannelComponent::crbegin()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent7crbeginEv')
    iterator = QChannelComponent.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannelComponent as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QChannelComponent::crend() const': an iterator standing
    past the first key frame, where an iterator going from the last key frame
    to the first ends: nothing to walk, and what 'it == component.crend()'
    compares with. The same as 'rend()' gives, as in Qt. Written by hand on
    2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QKeyFrame *>', is the cute
    QChannelComponent.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QChannelComponent::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QChannelComponent.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannelComponent::crend() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent5crendEv')
    iterator = QChannelComponent.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannelComponent as long as it lives.
    iterator._standOn(self)
    return iterator

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QChannelComponent::rbegin() const': an iterator standing
    at the last key frame, going towards the first, which 'for frame in
    component.rbegin()' walks. Written by hand on 2026-12-12: the iterator,
    C++'s 'std::reverse_iterator<const QKeyFrame *>', is the cute
    QChannelComponent.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QChannelComponent::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QChannelComponent.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannelComponent::rbegin()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent6rbeginEv')
    iterator = QChannelComponent.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannelComponent as long as it lives.
    iterator._standOn(self)
    return iterator

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QChannelComponent::rend() const': an iterator standing
    past the first key frame, where an iterator going from the last key frame
    to the first ends: nothing to walk, and what 'it == component.rend()'
    compares with. Written by hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QKeyFrame *>', is the cute
    QChannelComponent.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelcomponent.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QChannelComponent::const_reverse_iterator around the copy Qt
      gave back. Python owns it, and it holds this QChannelComponent.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannelComponent::rend() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation17QChannelComponent4rendEv')
    iterator = QChannelComponent.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannelComponent as long as it lives.
    iterator._standOn(self)
    return iterator
