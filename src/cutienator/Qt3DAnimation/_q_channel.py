"""
Qt3DAnimation::QChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/qchannel.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__getitem__', '__iter__', '__reversed__',
#  'const_reverse_iterator', 'crbegin', 'crend', 'rbegin', 'rend', written by
#  hand on 2026-12-12 (the four reverse ones first on 2026-12-05), and
#  'insertChannelComponent', 'removeChannelComponent', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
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


class QChannel(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QChannel: a plain Python object
  standing in front of one C++ Qt3DAnimation::QChannel.

  C++ hands a Qt3DAnimation::QChannel around as a copy, so every C++
  Qt3DAnimation::QChannel behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QChannel that has a ritual and that
  Python can call so far, 22 names in all: 'setName', 'name',
  'setJointIndex', 'jointIndex', 'channelComponentCount',
  'appendChannelComponent', 'insertChannelComponent',
  'removeChannelComponent', 'clearChannelComponents', 'begin', 'cbegin',
  'end', 'cend', 'rbegin', 'crbegin', 'rend', 'crend', '__eq__', '__ne__',
  '__getitem__', '__iter__', '__reversed__'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QChannel &Qt3DAnimation::QChannel::operator=(const QChannel &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'Qt3DAnimation::QChannel::~QChannel()': the destructor: Python
    removes its C++ Qt3DAnimation::QChannel by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QChannel is created at the first use, not by
    'Qt3DAnimation::QChannel(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QChannel back gives a copy the ritual
    made for Python, in a new cute Qt3DAnimation::QChannel.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand
    (2026-12-12): each gives a cute 'QChannel.const_reverse_iterator', C++'s
    'std::reverse_iterator<const QChannelComponent *>', with C++'s operators
    on rituals written by hand: 'it[n]' giving a copy of a channel component,
    'it + n', 'it - other', 'it += 1' as C++'s '++it', the comparisons, and
    'for component in it'. It holds the QChannel.
  - 'channel[index]' gives a copy of the channel component at a place, as C++
    reads it through 'begin()', 'begin()[index]'; a place below 0 counts from
    the end, and one the channel does not have is refused with 'IndexError'
    before C++. 'for x in channel' and 'reversed(channel)' go through them,
    by hand (2026-12-12).
  """

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DAnimation::QChannel::const_reverse_iterator,
    C++'s 'std::reverse_iterator<const QChannelComponent *>': a plain Python
    object standing in front of one, which stands at a channel component of a
    QChannel and goes from the last channel component to the first. 'rbegin',
    'crbegin', 'rend' and 'crend' give it. Written by hand on 2026-12-12, on
    rituals written by hand, each one operator C++ writes on such an
    iterator; no class run writes it.

    A C++ QChannel::const_reverse_iterator behind a cute one is Python's own,
    made for it by a ritual: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes. It holds the QChannel
    that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': a copy of the channel component 'n' steps on,
      towards the first; 'it[0]' is C++'s '*it', a copy of the channel
      component it stands at. A cute QChannelComponent, as 'channel[index]'
      gives one.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or back;
      'it += n' and 'it -= n' step this one, so C++'s '++it' is 'it += 1' and
      '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it' stands,
      so 'channel.crend() - channel.crbegin()' is the count of channel
      components.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <= other'
      and 'it >= other', as C++ compares them: 'it < other' where 'it' stands
      before 'other' on the way from the last channel component to the first.
    - 'for component in it': a copy of each channel component from the one it
      stands at to the first, as C++'s 'for (; it != channel.crend(); ++it)'
      reads them; the iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QChannel gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the QChannel it came from, by the place
      of a channel component: after a change of that QChannel it reads what
      stands there then, or raises 'IndexError' where nothing does. Walk it
      before changing the QChannel.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for is
    #  'Qt3DAnimation::QChannel::const_reverse_iterator'. Its '__qt_class__'
    #  says so once the table of late names of Qt3DAnimation,
    #  '__late_names__', holds 'QChannel.const_reverse_iterator': MetaCute
    #  refuses a class whose body names a class of Qt the table does not
    #  know.

    #  The ritual removing a C++ QChannel::const_reverse_iterator a ritual
    #  made for Python. Naming it makes Python own every one behind a cute
    #  one.
    __delete_ritual__ = (
        'ritual_drop_Qt3DAnimation_QChannel__Qt3DAnimation_QChannel_const_re'
        'verse_iterator')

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
    def __getitem__(self, n: int) -> Qt3DAnimation.QChannelComponent:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'Qt3DAnimation::QChannel::const_reverse_iterator', by a
      ritual written by hand: a copy of the channel component 'n' steps on
      from where the iterator stands, towards the first; 'it[0]' is the one
      it stands at, C++'s '*it'. A step past the channel components is
      refused, which C++ does not look at.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      Qt3DAnimation.QChannelComponent
        A new cute QChannelComponent around a copy of the channel component.
        Python owns it, and a change made to it leaves the QChannel as it is.

      Raises
      ------

      IndexError
        There is none there: the step goes past the last or before the first,
        or the QChannel has changed since.

      TypeError
        The iterator holds no QChannel: no function of one gave it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QChannel):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so what it
        steps on is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QChannel').split()))
      count = QChannel.channelComponentCount(owner)
      place = self - owner.crbegin() + n
      if not 0 <= place < count:
        infoSpec = """The QChannel holds %d channel components, and
        %d steps on from this iterator there is none."""
        raise IndexError(' '.join((infoSpec % (count, n)).split()))
      address = self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_at', n,
      )
      return Qt3DAnimation.QChannelComponent._cuteOwning(address)

    @overload(THIS)
    def __eq__(self, other: QChannel.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same channel component.

      Parameters
      ----------

      other : QChannel.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_equal',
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
    def __ne__(self, other: QChannel.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QChannel.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_equal',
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
    def __lt__(self, other: QChannel.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other' on
      the way from the last channel component to the first, which is C++'s 'x
      - y < 0': on the ritual of '__sub__'.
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
    def __gt__(self, other: QChannel.const_reverse_iterator) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other' on
      the way from the last channel component to the first, which is C++'s 'x
      - y > 0': on the ritual of '__sub__'.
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
    def __le__(self, other: QChannel.const_reverse_iterator) -> bool:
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
    def __ge__(self, other: QChannel.const_reverse_iterator) -> bool:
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
    def __add__(self, n: int) -> QChannel.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      reverse_iterator::operator+(difference_type n) const', by a ritual
      written by hand: a new iterator 'n' steps on, towards the first channel
      component, back with 'n' below 0. It holds the QChannel this one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QChannel.const_reverse_iterator
        A new cute QChannel::const_reverse_iterator around the one the ritual
        made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_plus', n,
      )
      made = QChannel.const_reverse_iterator._cuteOwning(address)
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
    def __radd__(self, n: int) -> QChannel.const_reverse_iterator:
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
    def __sub__(self, other: QChannel.const_reverse_iterator) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QChannel.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QChannel.const_reverse_iterator:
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
    def __iadd__(self, n: int) -> QChannel.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      &reverse_iterator::operator+=(difference_type n)', by a ritual written
      by hand: this iterator steps 'n' on, towards the first channel
      component, back with 'n' below 0; C++'s '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_channel_reverse_iterator_step', n,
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
    def __isub__(self, n: int) -> QChannel.const_reverse_iterator:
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
          'ritual_cute_channel_reverse_iterator_step', -n,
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

    def __iter__(self) -> Iterator[Qt3DAnimation.QChannelComponent]:
      """
      Gives a copy of each channel component from the one this iterator
      stands at to the first of the QChannel, as C++'s 'for (; it !=
      x.crend(); ++it)' reads them, as 'for component in x.rbegin()'. Written
      by hand: '__sub__' counts the steps to 'crend()' of the QChannel the
      iterator holds, once, and '__getitem__' reads each; the iterator itself
      stays where it stands. As in C++, the QChannel must not change while
      the walk goes on.

      Returns
      -------

      Iterator[Qt3DAnimation.QChannelComponent]
        A copy of each channel component, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QChannel: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QChannel):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QChannel').split()))
      count = owner.crend() - self

      def walk() -> Iterator[Qt3DAnimation.QChannelComponent]:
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
  __qt_class__ = 'Qt3DAnimation::QChannel'

  #  Qt's '~Qt3DAnimation::QChannel()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DAnimation::QChannel behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation8QChannelD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DAnimation::QChannel::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3danimation-qchannel.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::QChannel::name() const
    return self.uglySide.call('ritual_ZNK13Qt3DAnimation8QChannel4nameEv')

  def jointIndex(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::QChannel::jointIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#jointIndex
    """
    #  int Qt3DAnimation::QChannel::jointIndex() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel10jointIndexEv',
    )

  def channelComponentCount(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::QChannel::channelComponentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#channelComponentCount
    """
    #  int Qt3DAnimation::QChannel::channelComponentCount() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel21channelComponentCountEv',
    )

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannel::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3danimation-qchannel.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt3DAnimation::QChannel::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannel::begin() const
    return self.uglySide.call('ritual_ZNK13Qt3DAnimation8QChannel5beginEv')

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannel::cbegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3danimation-qchannel.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt3DAnimation::QChannel::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannel::cbegin() const
    return self.uglySide.call('ritual_ZNK13Qt3DAnimation8QChannel6cbeginEv')

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannel::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3danimation-qchannel.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt3DAnimation::QChannel::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannel::end() const
    return self.uglySide.call('ritual_ZNK13Qt3DAnimation8QChannel3endEv')

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QChannel::cend() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3danimation-qchannel.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt3DAnimation::QChannel::const_iterator',
      as a number; None when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QChannel::cend() const
    return self.uglySide.call('ritual_ZNK13Qt3DAnimation8QChannel4cendEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::setName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::QChannel::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel7setNameERK7QString', name,
    )

  @overload(int)
  def setJointIndex(self, jointIndex: int) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::setJointIndex(int jointIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#setJointIndex

    Parameters
    ----------

    jointIndex : int
      Passed on as it is.
    """
    #  void Qt3DAnimation::QChannel::setJointIndex(int jointIndex)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel13setJointIndexEi', jointIndex,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChannel:
    """
    Gives a new Qt3DAnimation::QChannel made by Qt's copy constructor: a C++
    Qt3DAnimation::QChannel of its own, which Python owns, holding what this
    one holds.
    """
    return QChannel(self)

  def __deepcopy__(self, memo: dict) -> QChannel:
    """As '__copy__': C++ copies a Qt3DAnimation::QChannel whole."""
    return QChannel(self)

  def __getitem__(self, index: int) -> Qt3DAnimation.QChannelComponent:
    """
    Gives a copy of the channel component at a place, as C++ reads it through
    'begin()', Qt's 'const_iterator' to the first of the
    'channelComponentCount()' channel components, which Qt keeps one after
    another: 'channel.begin()[index]' in C++ is 'channel[index]' here. A
    place below 0 counts from the end, as in a list of Python. Written by
    hand on 2026-12-12, on the ritual 'ritual_cute_channel_component_at'
    written by hand.

    Parameters
    ----------

    index : int
      The place of the channel component.

    Returns
    -------

    Qt3DAnimation.QChannelComponent
      A new cute QChannelComponent around a copy of it, which Python owns. A
      change made to it leaves the channel as it is, as a copy does in C++.

    Raises
    ------

    TypeException
      'index' is no 'int'.

    IndexError
      The channel has no channel component at the place. C++ would read past
      the channel components for such a place, so it is refused here, before
      C++.
    """
    if isinstance(index, bool) or not isinstance(index, int):
      raise TypeException('index', index, int)
    count = self.channelComponentCount()
    place = index + count if index < 0 else index
    if not 0 <= place < count:
      infoSpec = """The QChannel holds %d channel components and none
      at the place %d."""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    address = self.uglySide.call(
        'ritual_cute_channel_component_at', place)
    return Qt3DAnimation.QChannelComponent._cuteOwning(address)

  def __iter__(self) -> Iterator[Qt3DAnimation.QChannelComponent]:
    """
    Gives a copy of each channel component in turn, as '__getitem__' gives
    it, from the first up to the count 'channelComponentCount' gives. Qt goes
    through them by 'begin()' and 'end()': this does the same in Python.
    Written by hand on 2026-12-12.
    """
    for index in range(self.channelComponentCount()):
      yield self[index]

  def __reversed__(self) -> Iterator[Qt3DAnimation.QChannelComponent]:
    """
    Gives a copy of each channel component in turn, as '__getitem__' gives
    it, from the last down to the first: what Qt's 'rbegin()' walks to
    'rend()', and what 'for component in channel.rbegin()' gives. Written by
    hand on 2026-12-12.
    """
    for index in range(self.channelComponentCount() - 1, -1, -1):
      yield self[index]

  @overload(THIS)
  def __eq__(self, a1: QChannel) -> bool:
    """
    Calls Qt's 'bool operator==(const QChannel &a0, const QChannel &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#operator==

    Parameters
    ----------

    a1 : QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.
    """
    #  bool operator==(const QChannel &a0, const QChannel &a1)
    return Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimationeqERKNS_8QChannelES2_',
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
  def __ne__(self, a1: QChannel) -> bool:
    """
    Calls Qt's 'bool operator!=(const QChannel &a0, const QChannel &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#operator!=

    Parameters
    ----------

    a1 : QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.
    """
    #  bool operator!=(const QChannel &a0, const QChannel &a1)
    return Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimationneERKNS_8QChannelES2_',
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
    Notes what was given, for Qt's 'Qt3DAnimation::QChannel::QChannel()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#QChannel
    """
    #  Qt3DAnimation::QChannel::QChannel()
    self._noteCreation(QChannel, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation8QChannelC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's 'Qt3DAnimation::QChannel::QChannel(const
    QString &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#QChannel

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DAnimation::QChannel::QChannel(const QString &name)
    self._noteCreation(QChannel, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation8QChannelC1ERK7QString',
        name,
    ))

  @overload(THIS)
  def __init__(self, a0: QChannel) -> None:
    """
    Calls Qt's 'Qt3DAnimation::QChannel::QChannel(const QChannel &a0)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#QChannel

    Parameters
    ----------

    a0 : QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.
    """
    #  Qt3DAnimation::QChannel::QChannel(const QChannel &a0)
    self._noteCreation(QChannel, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation8QChannelC1ERKS0_',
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

  @overload(WAIT['Qt3DAnimation.QChannelComponent'])
  def appendChannelComponent(
      self,
      component: Qt3DAnimation.QChannelComponent,
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::appendChannelComponent(const
    QChannelComponent &component)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#appendChannelComponent

    Parameters
    ----------

    component : Qt3DAnimation.QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.
    """
    #  void Qt3DAnimation::QChannel::appendChannelComponent(const
    #      QChannelComponent &component)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel22appendChannelComponentERKNS_17Q'
        'ChannelComponentE',
        self._valueOf(component),
    )

  @overload(int, WAIT['Qt3DAnimation.QChannelComponent'])
  def insertChannelComponent(
      self,
      index: int,
      component: Qt3DAnimation.QChannelComponent,
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::insertChannelComponent(int
    index, const QChannelComponent &component)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#insertChannelComponent

    Parameters
    ----------

    index : int
      Passed on as it is.

    component : Qt3DAnimation.QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.

    Raises
    ------

    IndexError
      There is no such place, and it is not the one behind the last.
    """
    #  void Qt3DAnimation::QChannel::insertChannelComponent(int index, const
    #      QChannelComponent &component)
    count = QChannel.channelComponentCount(self)
    if not 0 <= index <= count:
      infoSpec = """a QChannel of %d channel components
      has no place %d to put one at"""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel22insertChannelComponentEiRKNS_17'
        'QChannelComponentE',
        index, self._valueOf(component),
    )

  @overload(int)
  def removeChannelComponent(self, index: int) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::removeChannelComponent(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#removeChannelComponent

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such place.
    """
    #  void Qt3DAnimation::QChannel::removeChannelComponent(int index)
    self._placeAt(index, QChannel.channelComponentCount(self))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel22removeChannelComponentEi', index,
    )

  def clearChannelComponents(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QChannel::clearChannelComponents()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#clearChannelComponents
    """
    #  void Qt3DAnimation::QChannel::clearChannelComponents()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation8QChannel22clearChannelComponentsEv',
    )

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator Qt3DAnimation::QChannel::crbegin()
    const': an iterator standing at the last channel component, going towards
    the first, which 'for component in channel.crbegin()' walks. The same as
    'rbegin()' gives, as in Qt. Written by hand on 2026-12-12: the iterator,
    C++'s 'std::reverse_iterator<const QChannelComponent *>', is the cute
    QChannel.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QChannel::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QChannel.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannel::crbegin() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel7crbeginEv')
    iterator = QChannel.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannel as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator Qt3DAnimation::QChannel::crend()
    const': an iterator standing past the first channel component, where an
    iterator going from the last channel component to the first ends: nothing
    to walk, and what 'it == channel.crend()' compares with. The same as
    'rend()' gives, as in Qt. Written by hand on 2026-12-12: the iterator,
    C++'s 'std::reverse_iterator<const QChannelComponent *>', is the cute
    QChannel.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QChannel::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QChannel.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannel::crend() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel5crendEv')
    iterator = QChannel.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannel as long as it lives.
    iterator._standOn(self)
    return iterator

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator Qt3DAnimation::QChannel::rbegin()
    const': an iterator standing at the last channel component, going towards
    the first, which 'for component in channel.rbegin()' walks. Written by
    hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannelComponent *>', is the cute
    QChannel.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QChannel::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QChannel.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannel::rbegin() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel6rbeginEv')
    iterator = QChannel.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannel as long as it lives.
    iterator._standOn(self)
    return iterator

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator Qt3DAnimation::QChannel::rend()
    const': an iterator standing past the first channel component, where an
    iterator going from the last channel component to the first ends: nothing
    to walk, and what 'it == channel.rend()' compares with. Written by hand
    on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannelComponent *>', is the cute
    QChannel.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannel.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QChannel::const_reverse_iterator around the copy Qt gave
      back. Python owns it, and it holds this QChannel.
    """
    #  const_reverse_iterator Qt3DAnimation::QChannel::rend() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation8QChannel4rendEv')
    iterator = QChannel.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QChannel as long as it lives.
    iterator._standOn(self)
    return iterator
