"""
Qt3DAnimation::QAnimationClipData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/qanimationclipdata.h, Qt 6.12.0. Changes made here are lost,
#  save '__doc__', '__getitem__', '__iter__', '__reversed__',
#  'const_reverse_iterator', 'crbegin', 'crend', 'rbegin', 'rend', written by
#  hand on 2026-12-12 (the four reverse ones first on 2026-12-05), and
#  'insertChannel', 'removeChannel', written by hand on 2026-12-23, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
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


class QAnimationClipData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClipData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QAnimationClipData.

  C++ hands a Qt3DAnimation::QAnimationClipData around as a copy, so every
  C++ Qt3DAnimation::QAnimationClipData behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationClipData that has a ritual
  and that Python can call so far, 21 names in all: 'setName', 'name',
  'channelCount', 'appendChannel', 'insertChannel', 'removeChannel',
  'clearChannels', 'isValid', 'begin', 'cbegin', 'end', 'cend', 'rbegin',
  'crbegin', 'rend', 'crend', '__eq__', '__ne__', '__getitem__', '__iter__',
  '__reversed__'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAnimationClipData
    &Qt3DAnimation::QAnimationClipData::operator=(const QAnimationClipData
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'Qt3DAnimation::QAnimationClipData::~QAnimationClipData()': the
    destructor: Python removes its C++ Qt3DAnimation::QAnimationClipData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClipData is created at the first use,
    not by 'Qt3DAnimation::QAnimationClipData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAnimationClipData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QAnimationClipData.
  - Qt's 'rbegin', 'rend', 'crbegin' and 'crend' are written by hand
    (2026-12-12): each gives a cute
    'QAnimationClipData.const_reverse_iterator', C++'s
    'std::reverse_iterator<const QChannel *>', with C++'s operators on
    rituals written by hand: 'it[n]' giving a copy of a channel, 'it + n',
    'it - other', 'it += 1' as C++'s '++it', the comparisons, and 'for
    channel in it'. It holds the QAnimationClipData.
  - 'clip[index]' gives a copy of the channel at a place, as C++ reads it
    through 'begin()', 'begin()[index]'; a place below 0 counts from the end,
    and one the clip does not have is refused with 'IndexError' before C++.
    'for x in clip' and 'reversed(clip)' go through them, by hand
    (2026-12-12).
  """

  class const_reverse_iterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DAnimation::QAnimationClipData::const_reverse_iterator, C++'s
    'std::reverse_iterator<const QChannel *>': a plain Python object standing
    in front of one, which stands at a channel of a QAnimationClipData and
    goes from the last channel to the first. 'rbegin', 'crbegin', 'rend' and
    'crend' give it. Written by hand on 2026-12-12, on rituals written by
    hand, each one operator C++ writes on such an iterator; no class run
    writes it.

    A C++ QAnimationClipData::const_reverse_iterator behind a cute one is
    Python's own, made for it by a ritual: it is removed, by the ritual named
    in '__delete_ritual__', when the cute object goes. It holds the
    QAnimationClipData that gave it, which so lives at least as long.

    What exists
    -----------

    - 'it[n]', C++'s 'it[n]': a copy of the channel 'n' steps on, towards the
      first; 'it[0]' is C++'s '*it', a copy of the channel it stands at. A
      cute QChannel, as 'clip[index]' gives one.
    - 'it + n', 'n + it' and 'it - n': a new iterator 'n' steps on, or back;
      'it += n' and 'it -= n' step this one, so C++'s '++it' is 'it += 1' and
      '--it' is 'it -= 1'.
    - 'it - other': how many steps 'other' takes to stand where 'it' stands,
      so 'clip.crend() - clip.crbegin()' is the count of channels.
    - 'it == other', 'it != other', 'it < other', 'it > other', 'it <= other'
      and 'it >= other', as C++ compares them: 'it < other' where 'it' stands
      before 'other' on the way from the last channel to the first.
    - 'for channel in it': a copy of each channel from the one it stands at
      to the first, as C++'s 'for (; it != clip.crend(); ++it)' reads them;
      the iterator itself stays where it stands.

    What to expect
    --------------

    - Python cannot make one: a function of the QAnimationClipData gives it.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - As in C++, the iterator reads the QAnimationClipData it came from, by
      the place of a channel: after a change of that QAnimationClipData it
      reads what stands there then, or raises 'IndexError' where nothing
      does. Walk it before changing the QAnimationClipData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for is
    #  'Qt3DAnimation::QAnimationClipData::const_reverse_iterator'. Its
    #  '__qt_class__' says so once the table of late names of Qt3DAnimation,
    #  '__late_names__', holds 'QAnimationClipData.const_reverse_iterator':
    #  MetaCute refuses a class whose body names a class of Qt the table does
    #  not know.

    #  The ritual removing a C++ QAnimationClipData::const_reverse_iterator a
    #  ritual made for Python. Naming it makes Python own every one behind a
    #  cute one.
    __delete_ritual__ = (
        'ritual_drop_Qt3DAnimation_QAnimationClipData__Qt3DAnimation_QAnimat'
        'ionClipData_const_reverse_iterator')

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
    def __getitem__(self, n: int) -> Qt3DAnimation.QChannel:
      """
      Calls C++'s 'reference reverse_iterator::operator[](difference_type n)
      const' of 'Qt3DAnimation::QAnimationClipData::const_reverse_iterator',
      by a ritual written by hand: a copy of the channel 'n' steps on from
      where the iterator stands, towards the first; 'it[0]' is the one it
      stands at, C++'s '*it'. A step past the channels is refused, which C++
      does not look at.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      Qt3DAnimation.QChannel
        A new cute QChannel around a copy of the channel. Python owns it, and
        a change made to it leaves the QAnimationClipData as it is.

      Raises
      ------

      IndexError
        There is none there: the step goes past the last or before the first,
        or the QAnimationClipData has changed since.

      TypeError
        The iterator holds no QAnimationClipData: no function of one gave it.
      """
      #  reference reverse_iterator::operator[](difference_type n) const
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QAnimationClipData):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so what it
        steps on is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QAnimationClipData').split()))
      count = QAnimationClipData.channelCount(owner)
      place = self - owner.crbegin() + n
      if not 0 <= place < count:
        infoSpec = """The QAnimationClipData holds %d channels, and
        %d steps on from this iterator there is none."""
        raise IndexError(' '.join((infoSpec % (count, n)).split()))
      address = self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_at', n,
      )
      return Qt3DAnimation.QChannel._cuteOwning(address)

    @overload(THIS)
    def __eq__(
        self,
        other: QAnimationClipData.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator==(const reverse_iterator &x, const
      reverse_iterator &y)', by a ritual written by hand: whether both
      stand at the same channel.

      Parameters
      ----------

      other : QAnimationClipData.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator==(const reverse_iterator &x, const reverse_iterator
      #      &y)
      return self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_equal',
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
        other: QAnimationClipData.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator!=(const reverse_iterator &x, const
      reverse_iterator &y)', which is C++'s '!(x == y)': on the ritual of
      '__eq__'.

      Parameters
      ----------

      other : QAnimationClipData.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  bool operator!=(const reverse_iterator &x, const reverse_iterator
      #      &y), as !(x == y)
      return not self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_equal',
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
        other: QAnimationClipData.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator<(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands before 'other' on
      the way from the last channel to the first, which is C++'s 'x - y < 0':
      on the ritual of '__sub__'.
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
        other: QAnimationClipData.const_reverse_iterator,
    ) -> bool:
      """
      Calls C++'s 'bool operator>(const reverse_iterator &x, const
      reverse_iterator &y)': whether this iterator stands after 'other' on
      the way from the last channel to the first, which is C++'s 'x - y > 0':
      on the ritual of '__sub__'.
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
        other: QAnimationClipData.const_reverse_iterator,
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
        other: QAnimationClipData.const_reverse_iterator,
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
    def __add__(self, n: int) -> QAnimationClipData.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      reverse_iterator::operator+(difference_type n) const', by a ritual
      written by hand: a new iterator 'n' steps on, towards the first
      channel, back with 'n' below 0. It holds the QAnimationClipData this
      one holds.

      Parameters
      ----------

      n : int
        Passed on as it is.

      Returns
      -------

      QAnimationClipData.const_reverse_iterator
        A new cute QAnimationClipData::const_reverse_iterator around the one
        the ritual made. Python owns it.
      """
      #  reverse_iterator reverse_iterator::operator+(difference_type n)
      #      const
      address = self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_plus', n,
      )
      made = QAnimationClipData.const_reverse_iterator._cuteOwning(address)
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
    def __radd__(self, n: int) -> QAnimationClipData.const_reverse_iterator:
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
        other: QAnimationClipData.const_reverse_iterator,
    ) -> int:
      """
      Calls C++'s 'difference_type operator-(const reverse_iterator &x,
      const reverse_iterator &y)', by a ritual written by hand: how many
      steps 'other' takes to stand where this iterator stands, below 0
      where this one stands before it.

      Parameters
      ----------

      other : QAnimationClipData.const_reverse_iterator
        Passed on as a value: C++ reads it, and it stays Python's own.
      """
      #  difference_type operator-(const reverse_iterator &x, const
      #      reverse_iterator &y)
      return self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_minus',
          self._valueOf(other),
      )

    @overload(int)
    def __sub__(self, n: int) -> QAnimationClipData.const_reverse_iterator:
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
    def __iadd__(self, n: int) -> QAnimationClipData.const_reverse_iterator:
      """
      Calls C++'s 'reverse_iterator
      &reverse_iterator::operator+=(difference_type n)', by a ritual written
      by hand: this iterator steps 'n' on, towards the first channel, back
      with 'n' below 0; C++'s '++it' is 'it += 1'.

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  reverse_iterator &reverse_iterator::operator+=(difference_type n)
      self.uglySide.call(
          'ritual_cute_animation_clip_data_reverse_iterator_step', n,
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
    def __isub__(self, n: int) -> QAnimationClipData.const_reverse_iterator:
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
          'ritual_cute_animation_clip_data_reverse_iterator_step', -n,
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

    def __iter__(self) -> Iterator[Qt3DAnimation.QChannel]:
      """
      Gives a copy of each channel from the one this iterator stands at to
      the first of the QAnimationClipData, as C++'s 'for (; it != x.crend();
      ++it)' reads them, as 'for channel in x.rbegin()'. Written by hand:
      '__sub__' counts the steps to 'crend()' of the QAnimationClipData the
      iterator holds, once, and '__getitem__' reads each; the iterator itself
      stays where it stands. As in C++, the QAnimationClipData must not
      change while the walk goes on.

      Returns
      -------

      Iterator[Qt3DAnimation.QChannel]
        A copy of each channel, as '__getitem__' gives it.

      Raises
      ------

      TypeError
        The iterator holds no QAnimationClipData: no function of one gave it.
      """
      for owner in self.__stands_on__ or ():
        if isinstance(owner, QAnimationClipData):
          break
      else:
        infoSpec = """This const_reverse_iterator holds no %s, so
        where it ends is not known: no function of one gave it."""
        raise TypeError(' '.join((infoSpec % 'QAnimationClipData').split()))
      count = owner.crend() - self

      def walk() -> Iterator[Qt3DAnimation.QChannel]:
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
  __qt_class__ = 'Qt3DAnimation::QAnimationClipData'

  #  Qt's '~Qt3DAnimation::QAnimationClipData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QAnimationClipData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation18QAnimationClipDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DAnimation::QAnimationClipData::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DAnimation::QAnimationClipData::name() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData4nameEv',
    )

  def channelCount(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::QAnimationClipData::channelCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#channelCount
    """
    #  int Qt3DAnimation::QAnimationClipData::channelCount() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData12channelCountEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::QAnimationClipData::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#isValid
    """
    #  bool Qt3DAnimation::QAnimationClipData::isValid() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData7isValidEv',
    )

  def begin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QAnimationClipData::begin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#begin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QAnimationClipData::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QAnimationClipData::begin() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData5beginEv',
    )

  def cbegin(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QAnimationClipData::cbegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#cbegin

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QAnimationClipData::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QAnimationClipData::cbegin() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData6cbeginEv',
    )

  def end(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QAnimationClipData::end()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#end

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QAnimationClipData::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QAnimationClipData::end() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData3endEv',
    )

  def cend(self) -> Optional[int]:
    """
    Calls Qt's 'const_iterator Qt3DAnimation::QAnimationClipData::cend()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#cend

    Returns
    -------

    Optional[int]
      The address Qt gave back, a
      'Qt3DAnimation::QAnimationClipData::const_iterator', as a number; None
      when Qt gave back no address.
    """
    #  const_iterator Qt3DAnimation::QAnimationClipData::cend() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData4cendEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipData::setName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DAnimation::QAnimationClipData::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation18QAnimationClipData7setNameERK7QString',
        name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAnimationClipData:
    """
    Gives a new Qt3DAnimation::QAnimationClipData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAnimationClipData of its own, which
    Python owns, holding what this one holds.
    """
    return QAnimationClipData(self)

  def __deepcopy__(self, memo: dict) -> QAnimationClipData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAnimationClipData whole."""
    return QAnimationClipData(self)

  def __getitem__(self, index: int) -> Qt3DAnimation.QChannel:
    """
    Gives a copy of the channel at a place, as C++ reads it through
    'begin()', Qt's 'const_iterator' to the first of the 'channelCount()'
    channels, which Qt keeps one after another: 'clip.begin()[index]' in C++
    is 'clip[index]' here. A place below 0 counts from the end, as in a list
    of Python. Written by hand on 2026-12-12, on the ritual
    'ritual_cute_animation_clip_data_channel_at' written by hand.

    Parameters
    ----------

    index : int
      The place of the channel.

    Returns
    -------

    Qt3DAnimation.QChannel
      A new cute QChannel around a copy of it, which Python owns. A change
      made to it leaves the clip as it is, as a copy does in C++.

    Raises
    ------

    TypeException
      'index' is no 'int'.

    IndexError
      The clip has no channel at the place. C++ would read past the channels
      for such a place, so it is refused here, before C++.
    """
    if isinstance(index, bool) or not isinstance(index, int):
      raise TypeException('index', index, int)
    count = self.channelCount()
    place = index + count if index < 0 else index
    if not 0 <= place < count:
      infoSpec = """The QAnimationClipData holds %d channels and none
      at the place %d."""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    address = self.uglySide.call(
        'ritual_cute_animation_clip_data_channel_at', place)
    return Qt3DAnimation.QChannel._cuteOwning(address)

  def __iter__(self) -> Iterator[Qt3DAnimation.QChannel]:
    """
    Gives a copy of each channel in turn, as '__getitem__' gives it, from the
    first up to the count 'channelCount' gives. Qt goes through them by
    'begin()' and 'end()': this does the same in Python. Written by hand on
    2026-12-12.
    """
    for index in range(self.channelCount()):
      yield self[index]

  def __reversed__(self) -> Iterator[Qt3DAnimation.QChannel]:
    """
    Gives a copy of each channel in turn, as '__getitem__' gives it, from the
    last down to the first: what Qt's 'rbegin()' walks to 'rend()', and what
    'for channel in clip.rbegin()' gives. Written by hand on 2026-12-12.
    """
    for index in range(self.channelCount() - 1, -1, -1):
      yield self[index]

  @overload(THIS)
  def __eq__(self, a1: QAnimationClipData) -> bool:
    """
    Calls Qt's 'bool operator==(const QAnimationClipData &a0, const
    QAnimationClipData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#operator==

    Parameters
    ----------

    a1 : QAnimationClipData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipData, which stays Python's own.
    """
    #  bool operator==(const QAnimationClipData &a0, const QAnimationClipData
    #      &a1)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimationeqERKNS_18QAnimationClipDataES2_',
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
  def __ne__(self, a1: QAnimationClipData) -> bool:
    """
    Calls Qt's 'bool operator!=(const QAnimationClipData &a0, const
    QAnimationClipData &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#operator!=

    Parameters
    ----------

    a1 : QAnimationClipData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipData, which stays Python's own.
    """
    #  bool operator!=(const QAnimationClipData &a0, const QAnimationClipData
    #      &a1)
    return Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimationneERKNS_18QAnimationClipDataES2_',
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
    'Qt3DAnimation::QAnimationClipData::QAnimationClipData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html
    """
    #  Qt3DAnimation::QAnimationClipData::QAnimationClipData()
    self._noteCreation(QAnimationClipData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation18QAnimationClipDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, rhs: QAnimationClipData) -> None:
    """
    Calls Qt's 'Qt3DAnimation::QAnimationClipData::QAnimationClipData(const
    QAnimationClipData &a0)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html

    Parameters
    ----------

    rhs : QAnimationClipData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipData, which stays Python's own.
    """
    #  Qt3DAnimation::QAnimationClipData::QAnimationClipData(const
    #      QAnimationClipData &a0)
    self._noteCreation(QAnimationClipData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation18QAnimationClipDataC1ERKS0_',
        self._valueOf(rhs),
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

  @overload(WAIT['Qt3DAnimation.QChannel'])
  def appendChannel(self, c: Qt3DAnimation.QChannel) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipData::appendChannel(const
    QChannel &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html

    Parameters
    ----------

    c : Qt3DAnimation.QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.
    """
    #  void Qt3DAnimation::QAnimationClipData::appendChannel(const QChannel
    #      &c)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation18QAnimationClipData13appendChannelERKNS_8'
        'QChannelE',
        self._valueOf(c),
    )

  @overload(int, WAIT['Qt3DAnimation.QChannel'])
  def insertChannel(self, index: int, c: Qt3DAnimation.QChannel) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipData::insertChannel(int
    index, const QChannel &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    c : Qt3DAnimation.QChannel
      Passed on as a value: Qt reads the C++ Qt3DAnimation::QChannel, which
      stays Python's own.

    Raises
    ------

    IndexError
      There is no such place, and it is not the one behind the last.
    """
    #  void Qt3DAnimation::QAnimationClipData::insertChannel(int index, const
    #      QChannel &c)
    count = QAnimationClipData.channelCount(self)
    if not 0 <= index <= count:
      infoSpec = """a QAnimationClipData of %d channels
      has no place %d to put one at"""
      raise IndexError(' '.join((infoSpec % (count, index)).split()))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation18QAnimationClipData13insertChannelEiRKNS_'
        '8QChannelE',
        index, self._valueOf(c),
    )

  @overload(int)
  def removeChannel(self, index: int) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipData::removeChannel(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such place.
    """
    #  void Qt3DAnimation::QAnimationClipData::removeChannel(int index)
    self._placeAt(index, QAnimationClipData.channelCount(self))
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation18QAnimationClipData13removeChannelEi',
        index,
    )

  def clearChannels(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::QAnimationClipData::clearChannels()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html
    """
    #  void Qt3DAnimation::QAnimationClipData::clearChannels()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation18QAnimationClipData13clearChannelsEv',
    )

  def crbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QAnimationClipData::crbegin() const': an iterator standing
    at the last channel, going towards the first, which 'for channel in
    clip.crbegin()' walks. The same as 'rbegin()' gives, as in Qt. Written by
    hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannel *>', is the cute
    QAnimationClipData.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#crbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QAnimationClipData::const_reverse_iterator around the copy
      Qt gave back. Python owns it, and it holds this QAnimationClipData.
    """
    #  const_reverse_iterator Qt3DAnimation::QAnimationClipData::crbegin()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData7crbeginEv')
    iterator = QAnimationClipData.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QAnimationClipData as long as it lives.
    iterator._standOn(self)
    return iterator

  def crend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QAnimationClipData::crend() const': an iterator standing
    past the first channel, where an iterator going from the last channel to
    the first ends: nothing to walk, and what 'it == clip.crend()' compares
    with. The same as 'rend()' gives, as in Qt. Written by hand on
    2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannel *>', is the cute
    QAnimationClipData.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#crend

    Returns
    -------

    const_reverse_iterator
      A new cute QAnimationClipData::const_reverse_iterator around the copy
      Qt gave back. Python owns it, and it holds this QAnimationClipData.
    """
    #  const_reverse_iterator Qt3DAnimation::QAnimationClipData::crend()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData5crendEv')
    iterator = QAnimationClipData.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QAnimationClipData as long as it lives.
    iterator._standOn(self)
    return iterator

  def rbegin(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QAnimationClipData::rbegin() const': an iterator standing
    at the last channel, going towards the first, which 'for channel in
    clip.rbegin()' walks. Written by hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannel *>', is the cute
    QAnimationClipData.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#rbegin

    Returns
    -------

    const_reverse_iterator
      A new cute QAnimationClipData::const_reverse_iterator around the copy
      Qt gave back. Python owns it, and it holds this QAnimationClipData.
    """
    #  const_reverse_iterator Qt3DAnimation::QAnimationClipData::rbegin()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData6rbeginEv')
    iterator = QAnimationClipData.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QAnimationClipData as long as it lives.
    iterator._standOn(self)
    return iterator

  def rend(self) -> const_reverse_iterator:
    """
    Calls Qt's 'const_reverse_iterator
    Qt3DAnimation::QAnimationClipData::rend() const': an iterator standing
    past the first channel, where an iterator going from the last channel to
    the first ends: nothing to walk, and what 'it == clip.rend()' compares
    with. Written by hand on 2026-12-12: the iterator, C++'s
    'std::reverse_iterator<const QChannel *>', is the cute
    QAnimationClipData.const_reverse_iterator.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipdata.html#rend

    Returns
    -------

    const_reverse_iterator
      A new cute QAnimationClipData::const_reverse_iterator around the copy
      Qt gave back. Python owns it, and it holds this QAnimationClipData.
    """
    #  const_reverse_iterator Qt3DAnimation::QAnimationClipData::rend() const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation18QAnimationClipData4rendEv')
    iterator = QAnimationClipData.const_reverse_iterator._cuteOwning(address)
    #  The iterator reads this QAnimationClipData as long as it lives.
    iterator._standOn(self)
    return iterator
