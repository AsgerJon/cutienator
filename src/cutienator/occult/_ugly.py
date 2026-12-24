"""
Ugly encapsulates the C++ representation of something cute.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import atexit
import ctypes
import functools
import gc
import re
import sys
import threading
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import EndMark, HalfAddress, Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple


class Ugly:
  """
  Stands for one C++ object on behalf of its cute side: it holds the
  address of the C++ object and runs rituals on it. The cute classes
  reach C++ through this class and nothing else.

    ugly = Ugly()
    ugly.setPartName('QtCore')    # the part of the cute class
    ugly.setAddress(address)      # what the creating ritual returned
    ugly.setCuteSide(cute)
    ugly.call(ritualName)         # the address is passed for you
    Ugly.at(address)              # the Ugly standing for that address
    ugly.setDeleteRitual(name)    # only for a copy Python owns
    ugly.standOn(other)           # only for one that reads another
    ugly.watch()                  # only for a QObject
    ugly.setOurs()                # only for an object of a Cute++ class
    ugly.setEmptied(reason)       # only for an object C++ moved from

  Terms
  -----

  - The address is the number saying where the C++ object is in memory.
  - The cute side is the Python object people use, as a 'QObject'.
  - A ritual is one plainly named function in cutienator's own shared
    object of a part of Qt, run through 'Rituals'.
  - The part is the part of Qt of the cute class, as 'QtCore'. A
    ritual is run as that part sees it: two parts may each have one by
    a name, as QtCharts and QtGraphs each one of 'QBarSeries'; see
    'Rituals.callFrom'.
  - Python owns a C++ object when the object is a copy that nothing in
    C++ knows of: one Python made of a class that can be copied, as a
    'QSize', or one a ritual made to hand a value back. Nothing but
    Python can ever remove such an object, so Python does.

  You provide
  -----------

  Two things, each through its setter, when the C++ object is created:

  - 'setAddress': where the C++ object is. Once only.
  - 'setCuteSide': the cute object this stands behind.

  And a third for a C++ object Python owns:

  - 'setDeleteRitual': the ritual that removes the C++ object.

  Before them, the cute side calls 'setPartName' with its part. Without
  it no ritual is run: a ritual is run only as a part sees it; see
  'call'.

  For a C++ object that is a QObject you also call 'watch', once. For
  one Python made of a Cute++ class you also call 'setOurs'.

  What to expect
  --------------

  - 'call' puts the address first, so a cute class never handles one.
  - 'Ugly.at' turns an address that C++ handed back into the Ugly
    standing for it. That is how 'child.parent()' gives the very cute
    object you already hold.
  - An Ugly keeps neither side alive. When its cute object goes, the
    Ugly goes too.
  - A C++ object Python does not own is left as it is, always. That is
    every 'QObject' and whatever else Qt hands out by its address: Qt
    may still use it, so Python never removes it.
  - A C++ object Python owns is removed when its Ugly goes, by the
    ritual given to 'setDeleteRitual'. It is not removed as the program
    ends: by then Qt may be gone, and the system takes the memory back
    anyway.
  - A C++ object Python owns that reads another Python owns for as long
    as it lives, its removal included, as an iterator reads its
    iterable, is removed before that one, in whatever order the two
    Uglies go; see 'standOn'.
  - One that reads a QObject, as a QPainter reads the QWidget it paints
    on, is of no use once Qt has removed that: 'getAddress' and 'call'
    raise 'RuntimeError', and its C++ object is left as it is, as its
    destructor would read what is gone; see 'readFrom'. 'stepOff' tells
    that it reads nothing any more, as a QPainter after 'end'.
  - Python stops owning a C++ object for good at 'disown'. The cute
    side calls that when it hands the address to Qt as an address,
    since Qt may then keep it. From there on the object is left as it
    is, as any other.
  - Qt removes a QObject when it sees fit: a parent removes its
    children when it goes. After 'watch', Qt itself tells when it has
    removed the C++ object, through a QPointer, Qt's own watcher of a
    QObject. 'isGone' then says so, 'getAddress' and 'call' raise
    'RuntimeError' in the place of handing C++ an address where nothing
    is any more, and 'Ugly.at' no longer finds this Ugly.
  - Only a QObject can be watched. For any other C++ object Python does
    not own, nothing notices when C++ deletes it, and an address held
    here can go bad.
  - A watched QObject that Qt holds, through a parent or a function of
    Qt that took its address, keeps its cute side alive, and this Ugly
    with it, for as long as Qt has not removed it: Qt may call on it a
    function the program wrote anew, or hand it back. See
    'keepCuteSide'. Where Qt holds it through a parent, the cute side
    of the parent holds it, so that Python's collector sees a circle
    the program makes through it, as a child naming its window, and
    takes the window once nothing else holds it; see '_keepWhereHeld'.
    One Qt does not hold, which Python alone holds, is removed by Qt's
    'deleteLater' when the program lets go of it, as PySide does; see
    'letGo'.
  - A function of Qt that took the address of one need not hold it for
    good. 'handOver' notes what a call is handed, and 'call' tells, once
    Qt has run, what it is kept for: nothing, where Qt only read it or
    where it is the parent; the object called, where that goes on using
    it, as the model of 'view.setModel(model)'; see '_settleHanded'. One
    with no parent is held by the cute side of each object using it, as
    a model by those of its views, so that Python's collector sees a
    circle through it too, as a model naming the window of its view;
    see '_findUsers'.
  - Qt calls some of its functions itself, as 'paintEvent', and a class
    of a program may write such a function anew. For that, the C++
    object Python makes is of a Cute++ class, built on the class
    of Qt, in which each such function asks Python first. 'isOurs' says
    whether the C++ object is of such a class. One that C++ made itself
    never is. What was handed over is noted by 'noteTaken' and taken
    back from C++ in 'letGo': an object waiting for its removal, whose
    cute side is gone, runs Qt's own functions.
  - C++ empties an object it moves from, as the move constructor of
    QHttpServerResponder does with the responder it is given: what the
    object held is taken, and every function of it would read through
    nothing and end the program. The cute side calls 'setEmptied' on the
    Ugly of such an object. 'isEmptied' then says so, and 'getAddress',
    'call' and 'disown' raise 'RuntimeError', naming the object and the
    reason, before anything reaches C++: the object is then no use, not
    to a ritual of its own, nor handed to another. Its removal is left
    as it was: C++ removes an object moved from as any, so the delete
    ritual of one Python owns still runs when the Ugly goes. 'letGo'
    does nothing for it, as 'deleteLater' is a function of the object.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _release(removal: Dict[str, Any]) -> None:
    """
    Lets go of one hold on the removal of a C++ object Python owns. The
    one letting go last runs the delete ritual, and then lets go of the
    hold the object had on each object it stood on, which may remove
    those in turn. The watch 'setDeleteRitual' makes calls this when
    the Ugly goes, and so does the removal of each object standing on
    it; see 'standOn'.

    Which goes first does not matter: whichever lets go last removes.
    The entry 'pop' takes is the first, True, only for the last one
    letting go, and 'pop' is one step no other thread of Python cuts
    into, so of two letting go at once only one removes.

    Raises
    ------

    BaseException
      What a delete ritual raised, as NotImplementedError for a ritual
      not built here; see 'Rituals.callFrom'. It is raised once every
      hold the object had on what it stood on is let go of all the
      same, so that those are removed. One raised by a later removal
      is raised in its place, with the first as its context.
    """
    Ugly._releaseAll([removal])

  @staticmethod
  def _releaseAll(waiting: List[Dict[str, Any]]) -> None:
    """
    Lets go of one hold on the removal of each C++ object in 'waiting',
    and of what each of them stood on in turn; see '_release'. Should a
    delete ritual raise, the rest is let go of first, and the error is
    raised then.
    """
    while waiting:
      removal = waiting.pop()
      if not removal['holds'].pop():
        continue
      try:
        #  A destructor would read what Qt has removed; see 'readFrom'.
        if not Ugly._readsGone(removal):
          removal['remove']()
      except BaseException:
        #  What the object stood on is let go of all the same: raised
        #  here, the error would leave those never removed. An error of
        #  that has this one as its context, so neither is lost.
        waiting.extend(removal['under'])
        Ugly._releaseAll(waiting)
        raise
      waiting.extend(removal['under'])

  @staticmethod
  def _readsGone(removal: Dict[str, Any]) -> bool:
    """
    Says whether Qt has removed a QObject the C++ object of a removal
    reads, itself or through one it stands on: the QWidget of a QPainter,
    and so of a QPainterStateGuard on that QPainter.
    """
    for other in removal['reads']:
      if other.isGone() or other.isCutOff():
        return True
    for under in removal['under']:
      if Ugly._readsGone(under):
        return True
    return False

  @staticmethod
  def _handlingOf(ritualName: str, count: int) -> Optional[str]:
    """
    Says what the function of Qt a ritual runs does with a QObject it is
    handed, by what C++ and the name of the function tell:

    - 'read': reads it for the call alone. So does every function C++
      declares 'const', as 'QStyle::drawControl(..., widget) const'.
    - 'end': lets go of it, as 'removeEventFilter'.
    - 'set': goes on using it in the place of the one before, as
      'setModel' with nothing but the model.
    - 'add': goes on using it beside those before, as
      'installEventFilter', or 'setItemDelegateForRow(row, delegate)'.
    - None: nobody can tell, as 'createObject', whose result may use it.

    Parameters
    ----------

    ritualName : str
      The name of the ritual, which has in it the name C++ gives the
      function. Of one written by hand nobody can tell.

    count : int
      How many arguments the function takes.
    """
    known = Ugly.__handlings__
    if ritualName in known:
      found = known[ritualName]
    else:
      found, words = None, Ugly.__handling_words__
      parts = re.match(r'ritual_(?:own_)?ZN(K?)(\d.*)', ritualName)
      if parts is not None and parts.group(1):
        found = 'read'
      elif parts is not None:
        rest, name = parts.group(2), ''
        while rest[:1].isdigit():
          size = re.match(r'\d+', rest).group(0)
          name = rest[len(size):len(size) + int(size)]
          rest = rest[len(size) + int(size):]
        word = re.match(r'[a-z]*', name).group(0)
        if word in words['use'] and word != name:
          found = word
        elif word in words['end']:
          found = 'end'
        elif name in words['read']:
          found = 'read'
      known[ritualName] = found
    if found is None or found in ('read', 'end'):
      return found
    return 'set' if found == 'set' and count == 1 else 'add'

  @staticmethod
  def _parentAt(address: int) -> Optional[int]:
    """Gives the address of the parent of the QObject at an address, or
    None."""
    return Rituals.callFrom('QtCore', Ugly.__parent_ritual__, address)

  @staticmethod
  def endUses(user: int) -> None:
    """
    Qt is removing the QObject at an address, so what that used is needed
    by it no more, as the model of a view: each is let go of that nothing
    else needs; see '_endUse'. A function connected to the 'destroyed' of
    the user calls this; see '_noteUser'.
    """
    used = Ugly.__used_by__.pop(user, None)
    if used is None:
      return
    watcher = Ugly.__user_watchers__.pop(user)
    Rituals.callFrom('QtCore', Ugly.__watch_drop_ritual__, watcher)
    for key, ugly in used.items():
      ugly._endUse(user, key)

  @classmethod
  def isGoingAt(cls, address: int, *asked) -> bool:
    """
    Says whether the QObject at an address goes as soon as Qt's loop gets to
    it: it waits for its removal by 'deleteLater', which Qt marks, whoever
    called it, or a QObject it is a child of does, or it has no parent and
    all that use it go, as a scene whose one view the program let go of. One
    of the last kind stays where the program calls a function of it right
    now, as 'scene.render(painter)': then the program holds it. Written by
    hand on 2026-12-23 (the ledger's P234).

    Parameters
    ----------

    address : int
      The address of a QObject that is there.

    *asked : int
      The addresses this was asked of on the way here: two QObjects may use
      each other.
    """
    top = Rituals.callFrom('QtCore', cls.__stays_ritual__, address)
    if top is None:
      return True
    ugly = Ugly.__by_address__.get(top, None)
    users = None if ugly is None else ugly.__kept_for__
    if not users or top in asked or ugly._isCalledNow():
      return False
    for user in {user for user, _ in users}:
      if user not in Ugly.__user_watchers__ or cls._isUserGone(user):
        continue
      if not cls.isGoingAt(user, top, *asked):
        return False
    return True

  @staticmethod
  def dropLaid(address: int) -> None:
    """Forgets the layout an item was handed to, by the address of the item;
    see 'LayoutUgly.noteLaid'."""
    laid = Ugly.__laid_items__.pop(address, None)
    if laid is not None:
      Rituals.callFrom('QtCore', Ugly.__watch_drop_ritual__, laid[1])

  @staticmethod
  def _isUserGone(user: int) -> bool:
    """Says whether Qt has removed a QObject of '__used_by__', where
    nothing told: a QVideoSink cuts its connections as it goes, that to
    its 'destroyed' among them."""
    return Rituals.callFrom(
        'QtCore', Ugly.__watch_ask_ritual__, Ugly.__user_watchers__[user])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Every Ugly with an address, under that address. Held weakly.
  __by_address__ = weakref.WeakValueDictionary()

  #  The three rituals of Qt's 'QPointer<QObject>' a QObject is watched
  #  by: the one making a watcher of a QObject, the one asking it
  #  whether the QObject is gone, and the one removing the watcher.
  __watch_make_ritual__ = 'ritual_ZN8QPointerI7QObjectEC1IvEEPS0_'
  __watch_ask_ritual__ = 'ritual_ZNK8QPointerI7QObjectE6isNullEv'
  __watch_drop_ritual__ = 'ritual_ZN8QPointerI7QObjectED1Ev'
  #  The ritual of Qt's QObject that asks for its parent.
  __parent_ritual__ = 'ritual_ZNK7QObject6parentEv'
  #  The two 'letGo' removes a QObject by, each of which looks first whether
  #  it is there and has no parent: the one taking a function of the program
  #  back from it, and 'deleteLater'.
  __take_back_ritual__ = 'ritual_cute_let_go_take'
  __remove_ritual__ = 'ritual_cute_let_go'
  #  Five written by hand: the one noting a QObject whose cute side is
  #  kept, the one giving the address of the next of those Qt has removed,
  #  the one noting what it is kept for, the one giving the address of the
  #  user in the next use that is over, and the one giving the address of
  #  the next one kept whose parent Qt has changed since.
  __note_kept_ritual__ = 'ritual_cute_note_kept'
  __next_gone_ritual__ = 'ritual_cute_next_gone'
  __next_moved_ritual__ = 'ritual_cute_next_moved'
  __note_use_ritual__ = 'ritual_cute_note_use'
  __next_over_ritual__ = 'ritual_cute_next_use_over'
  #  One more: it gives the topmost QObject one is a child of, or None where
  #  one of them waits for its removal; see 'isGoingAt'.
  __stays_ritual__ = 'ritual_cute_top_that_stays'
  #  Every Ugly whose cute side is kept, by the address of its C++
  #  object; see 'keepCuteSide'. Held strongly.
  __kept_uglies__ = dict()  # type: Dict[int, Any]
  #  Every Ugly whose cute side the cute side of its parent holds, or
  #  those of the QObjects using it, by the address of its C++ object;
  #  see '_holdIn' and '_holdByUsers'. Held strongly: an Ugly holds its
  #  cute side weakly, so nothing here holds that.
  __held_index__ = dict()  # type: Dict[int, Any]
  #  Whether '_beforeCollect' is among Python's 'gc.callbacks'.
  __collect_noted__ = False  # type: bool
  #  How many changes of what holds a cute side run now: a collection
  #  Python starts in the middle of one leaves the moves to the next.
  __holding_now__ = 0  # type: int
  #  The addresses of the QObjects '_findHolder' looks for a parent of
  #  now, as it keeps the parent itself.
  __placing__ = set()  # type: Set[int]
  #  Every Ugly handed over whose call has not run yet, weakly, under the
  #  address it was handed over by, with the thread; see 'handOver'.
  __handed_over__ = dict()  # type: Dict[int, Tuple[int, Any]]
  #  The same for each Ugly of a C++ object that is no QObject, which Qt
  #  tells nothing of: its cute side holds that of the one it is handed
  #  to once the call has run; see '_holdHanded' (the ledger's P188).
  __handed_loose__ = Rituals.__handed_loose__  # type: Dict[int, Tuple]
  #  At how many of those 'takeLoose' looks for the ones that are gone.
  __loose_room__ = 256  # type: int
  #  What each QObject is still used by, as the model by its view: under
  #  the address of the user, under a key naming the call, the Ugly of the
  #  one used; see '_settleHanded'.
  __used_by__ = dict()  # type: Dict[int, Dict[Any, Any]]
  #  Where the C++ QPointer watching each of those users is.
  __user_watchers__ = dict()  # type: Dict[int, int]
  #  The rituals of functions that put one object in the place of another,
  #  as 'setModel', of which some call is noted in '__used_by__'.
  __replacing_rituals__ = set()  # type: Set[str]
  #  What the name of a function says Qt does with a QObject it is handed;
  #  see '_handlingOf'. 'use' is for a name going on with a capital.
  __handling_words__ = {
      'use': ('set', 'add', 'insert', 'install', 'append', 'prepend',
              'push', 'register', 'attach'),
      'read': ('polish', 'eventFilter'),
      'end': ('remove', 'uninstall', 'unregister', 'detach', 'unpolish'),
  }
  #  The names of the functions that put a widget or a layout they are handed
  #  inside of this one, or make a model the source of it; see
  #  '_refuseCircle'.
  __placing_words__ = re.compile(
      r'\d(?:(?:add|insert|set|replace)(?:Widget|Layout|PermanentWidget)|'
      r'(?:add|insert)(?:Tab|Row|Item|ToolBar|DockWidget)|addSubWindow|'
      r'addChild(?:Widget|Layout)|addScrollBarWidget|addPage|'
      r'set(?:Central|Menu|Corner|TitleBar|Side|Item|Index|Cell|Preview)'
      r'Widget|'
      r'set(?:Viewport|MenuBar|StatusBar|Page|TabButton)|'
      r'(?:set|add)SourceModel)E')
  __placing_rituals__ = dict()  # type: Dict[str, bool]
  #  The parts whose Cute++ classes that are no QObject tell of their end,
  #  the function each was handed for it, and the lock it is handed under;
  #  see 'noteEnd'.
  __telling_parts__ = ('QtCore', 'QtGui', 'QtWidgets')
  __end_calls__ = dict()  # type: Dict[str, Any]
  #  The Uglies that stand for an object beside the one '__by_address__'
  #  has, weakly, by its address; see 'setAddress'.
  __made_beside__ = dict()  # type: Dict[int, List[Any]]
  #  The Ugly of each object Qt has removed, for as long as the program holds
  #  its cute side, by the address it had; see 'endedAt'.
  __ended_by_address__ = weakref.WeakValueDictionary()
  __telling_lock__ = threading.Lock()
  #  Whether 'endTaken' has run.
  __taken_ended__ = False  # type: bool
  #  What '_handlingOf' found for each ritual.
  __handlings__ = dict()  # type: Dict[str, Optional[str]]
  #  The layout each layout item was handed to last that has a function a
  #  program wrote, by the address of the item, until that ends: its address,
  #  and where the C++ QPointer watching it is; see 'LayoutUgly.layoutAt'.
  __laid_items__ = dict()  # type: Dict[int, Tuple[int, int]]

  #  Fallback Variables

  #  Private Variables
  __cpp_address__ = None  # type: Optional[int]
  __cute_side__ = None  # type: Optional[weakref.ref]
  __delete_ritual__ = None  # type: Optional[str]
  #  The one it had as 'handOver' ran; see 'giveBack'.
  __handed_ritual__ = None  # type: Optional[str]
  #  The part of Qt of the cute side; see 'setPartName'.
  __part_name__ = None  # type: Optional[str]
  #  Lets go of the hold this Ugly has on the removal of its C++ object
  #  when it goes, for as long as Python owns the C++ object; see
  #  '_release'.
  __delete_watch__ = None  # type: Optional[weakref.finalize]
  #  The removal of the C++ object Python owns, shared by the watch above
  #  and by the removal of each C++ object standing on this one; see
  #  'standOn'. Under 'remove' the call running the delete ritual; under
  #  'holds' one entry for each that holds the removal back, this Ugly
  #  and each object standing on it not removed yet, the first entry
  #  True and every later one False; under 'under' the removals of what
  #  the object stands on, let go of once it is removed; under 'reads' the
  #  Uglies of the QObjects it reads, which Qt removes.
  __removal__ = None  # type: Optional[Dict[str, Any]]
  #  The Uglies of the devices the C++ object, a QObject, goes on writing;
  #  see 'readDevices'.
  __devices_read__ = None  # type: Optional[List[Ugly]]
  #  Where the C++ QPointer watching the C++ object is, after 'watch'.
  __watcher_address__ = None  # type: Optional[int]
  #  Whether the C++ object is of a Cute++ class; see 'setOurs'.
  __is_ours__ = False  # type: bool
  #  Each function of Python handed to the C++ object: under its key the
  #  part, and the ritual that handed it over; see 'noteTaken'.
  __taken_keys__ = None  # type: Optional[Dict[bytes, Tuple[str, str]]]
  #  The cute side, held strongly while Qt holds the C++ object; see
  #  'keepCuteSide'.
  __kept_side__ = None  # type: Any
  #  Whether C++ has noted the C++ object, to tell of its end; see
  #  '_noteKept'.
  __end_noted__ = False  # type: bool
  #  What the cute side is kept for, where that is known: the users and
  #  the keys of '__used_by__'. None where it is kept until Qt removes
  #  the C++ object, or not at all.
  __kept_for__ = None  # type: Optional[Set[Tuple[int, Any]]]
  #  What '__kept_for__' was as 'handOver' was called.
  __kept_before__ = None  # type: Optional[Set[Tuple[int, Any]]]
  #  The Ugly of the parent whose cute side holds the cute side of this
  #  one, in the place of '__kept_side__', and its address; see
  #  '_holdIn'.
  __holder_ugly__ = None  # type: Any
  __held_in__ = None  # type: Optional[int]
  #  The Uglies of the children whose cute sides the cute side of this
  #  one holds, by address; see '_holdIn'.
  __held_uglies__ = None  # type: Optional[Dict[int, Any]]
  #  The Uglies of the QObjects whose cute sides hold the cute side, as
  #  the views of a model with no parent, by address; see
  #  '_holdByUsers'.
  __users_holding__ = None  # type: Optional[Dict[int, Any]]
  #  Whether the program alone holds the cute side, so that the C++
  #  object goes as it goes; see 'noteLetGo'.
  __let_go_noted__ = False  # type: bool
  #  Why the C++ object holds nothing any more, as C++ leaves one it
  #  moved from; see 'setEmptied'. None for one that holds what it did.
  __emptied_reason__ = None  # type: Optional[str]
  #  Whether C++ tells of the end of one Python did not make; see
  #  'haveTell'.
  __tells_end__ = False  # type: bool
  #  Whether that is because Qt has removed it; see 'endByQt'.
  __ended_by_qt__ = False  # type: bool
  #  The addresses of the parts of the C++ object; see 'addPartAddress'.
  __part_addresses__ = ()  # type: Tuple[int, ...]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getAddress(self) -> int:
    """
    Gives where the C++ object is in memory.

    Provided by you, through 'setAddress'. Nothing fills it in for you.

    Raises
    ------

    MissingVariable
      'setAddress' has not been called on this Ugly.

    RuntimeError
      Qt has removed the C++ object, which is known after 'watch'. Or
      it has removed one this C++ object reads; see 'readFrom'. Or the
      C++ object holds nothing any more, after 'setEmptied'. The
      address is of no use any more, so none is given.
    """
    if self.__cpp_address__ is None:
      raise MissingVariable(self, '__cpp_address__', int)
    if self.isGone():
      infoSpec = """Qt has removed the C++ object at %s, so the cute
      object in front of it stands for nothing any more. Qt removes a
      QObject together with its parent, and after 'deleteLater'."""
      info = infoSpec % hex(self.__cpp_address__)
      raise RuntimeError(' '.join(info.split()))
    removal = self.__removal__
    if (removal is not None and self._readsGone(removal)) or (
        self.__devices_read__ is not None and self.isCutOff()):
      infoSpec = """Qt has removed the object the C++ object at %s reads or
      writes, as the QWidget a QPainter paints on, or the device of a
      QTextStream, so it is of no use any more. A QPainter is let go of in
      time by 'end'."""
      info = infoSpec % hex(self.__cpp_address__)
      raise RuntimeError(' '.join(info.split()))
    self._refuseEmptied()
    return self.__cpp_address__

  def getPartName(self) -> Optional[str]:
    """
    Gives the part of Qt the rituals are run as seen from, as 'QtCore'.

    Provided by you, through 'setPartName'. None when it was not
    called: then no ritual is run.
    """
    return self.__part_name__

  def getCuteSide(self) -> Any:
    """
    Gives the cute object this Ugly stands behind.

    Provided by you, through 'setCuteSide'. Nothing fills it in for you.

    Raises
    ------

    MissingVariable
      'setCuteSide' has not been called on this Ugly.

    RuntimeError
      The cute object no longer exists.
    """
    if self.__cute_side__ is None:
      raise MissingVariable(self, '__cute_side__', object)
    cuteSide = self.__cute_side__()
    if cuteSide is None:
      infoSpec = """The cute object this Ugly stood behind no longer
      exists."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return cuteSide

  def getDeleteRitual(self) -> Optional[str]:
    """
    Gives the name of the ritual that removes the C++ object, or None
    for a C++ object Python does not own.

    Provided by you, through 'setDeleteRitual'. It is None again after
    'disown'.
    """
    return self.__delete_ritual__

  def isOwned(self) -> bool:
    """Says whether Python owns the C++ object, and so removes it when
    this Ugly goes."""
    return False if self.__delete_ritual__ is None else True

  def isOurs(self) -> bool:
    """
    Says whether the C++ object is of a Cute++ class, built on its
    class of Qt, in which Python can take functions over.

    Provided by you, through 'setOurs'. A cute function whose function
    of Qt can be taken over asks this: on such an object it runs the
    ritual of just the class's own function, so that 'super()' reaches
    Qt's own and not the Python function again.
    """
    return self.__is_ours__

  def hasTaken(self, asked: bytes) -> bool:
    """Says whether C++ was handed a function of the program for one of Qt,
    as 'noteTaken' was told it."""
    return asked in (self.__taken_keys__ or ())

  def isWatched(self) -> bool:
    """Says whether Qt watches the C++ object, which it does after
    'watch'."""
    return False if self.__watcher_address__ is None else True

  def isKept(self) -> bool:
    """Says whether the cute side is kept alive while Qt holds the C++
    object, by this class, by the cute side of its parent or by those of
    the QObjects using it; see 'keepCuteSide'."""
    if self.__kept_side__ is None and self.__held_in__ is None:
      return True if self.__users_holding__ else False
    return True

  def isHeldBySides(self) -> bool:
    """Says whether the cute side of the parent of the C++ object holds
    the cute side, or those of the QObjects using it; see '_holdIn' and
    '_holdByUsers'."""
    if self.__held_in__ is None:
      return True if self.__users_holding__ else False
    return True

  def isEmptied(self) -> bool:
    """Says whether the C++ object holds nothing any more, as C++
    leaves one it moved from; see 'setEmptied'."""
    return False if self.__emptied_reason__ is None else True

  def hasParent(self) -> bool:
    """Asks Qt whether the C++ QObject has a parent, which removes it
    when it goes itself. Only for a watched QObject."""
    parent = Rituals.callFrom(
        'QtCore', self.__parent_ritual__, self.getAddress())
    return True if parent else False

  def isReading(self) -> bool:
    """Says whether the C++ object goes on reading a QObject, which Qt
    has not removed, as a QPainter painting on a QWidget; see
    'readFrom'."""
    removal = self.__removal__
    if removal is None or not removal['reads']:
      return False
    return not Ugly._readsGone(removal)

  def isLoose(self) -> bool:
    """Says whether the C++ object, one Qt handed a function by its address
    or takes back from it, is known for the length of that call alone: False
    here; see 'SceneUgly.isLoose'."""
    return False

  def isGone(self) -> bool:
    """
    Says whether Qt has removed the C++ object.

    Found for you, by asking the QPointer that 'watch' made. Without
    'watch' nothing can tell, and the answer is False.
    """
    if self.__watcher_address__ is None:
      return False
    return Rituals.callFrom(
        'QtCore', self.__watch_ask_ritual__, self.__watcher_address__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setAddress(self, address: int) -> None:
    """
    Tells this Ugly where its C++ object is, and lets 'Ugly.at' find it
    by that address.

    Required before 'call'. It can be called once: an Ugly stands for
    one C++ object for as long as it exists.

    Parameters
    ----------

    address : int
      What the ritual creating the C++ object returned. A positive
      whole number.

    Raises
    ------

    TypeException
      'address' is not an 'int'.

    ValueError
      'address' is zero or negative, which is no place in memory.

    RuntimeError
      An address has been set on this Ugly already.
    """
    before = Ugly.__by_address__.get(address, None)
    self.setInnerAddress(address)
    type(self).__by_address__[address] = self
    if before is not None and before is not self and (
        before.__tells_end__ and not before.isEmptied()):
      #  A slot was handed the object while C++ made it, before its address
      #  came back: both cute objects stand for it, and both end with it.
      Ugly.__made_beside__.setdefault(address, []).append(
          weakref.ref(before))

  def setInnerAddress(self, address: int) -> None:
    """
    Tells this Ugly where its C++ object is, for an object that lives
    inside another, as a data member of a struct read in place, without
    letting 'Ugly.at' find it by that address. The address of the first
    member of a struct is the address of the struct itself, and 'Ugly.at'
    must keep giving the struct for it. Such an object is reached through
    the one it lives in, never by its address alone.

    It can be called once, as 'setAddress': an Ugly stands for one C++
    object for as long as it exists.

    Raises
    ------

    TypeException
      'address' is not an 'int'.

    ValueError
      'address' is zero or negative, which is no place in memory.

    RuntimeError
      An address has been set on this Ugly already.
    """
    number = address
    if type(address) is HalfAddress:
      #  That of an object with several halves; see 'CuteHalves'.
      number = int(address)
    elif isinstance(address, bool) or not isinstance(address, int):
      raise TypeException('address', address, int)
    if number <= 0:
      infoSpec = """An address is a positive whole number, but received
      %d."""
      raise ValueError(' '.join((infoSpec % number).split()))
    if self.__cpp_address__ is not None:
      infoSpec = """This Ugly already stands for the C++ object at %s and
      cannot be moved to %s."""
      info = infoSpec % (hex(self.__cpp_address__), hex(address))
      raise RuntimeError(' '.join(info.split()))
    self.__cpp_address__ = address

  def setPartName(self, partName: str) -> None:
    """
    Tells this Ugly the part of Qt of its cute side, as 'QtGraphs'.
    Its rituals are then run as that part sees them; see
    'Rituals.callFrom'. Call it first, before 'setDeleteRitual' and any
    ritual, once: without it no ritual is run.

    Raises
    ------

    TypeException
      'partName' is not text.

    RuntimeError
      A part was set on this Ugly already.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    if self.__part_name__ is not None:
      infoSpec = """The part of an Ugly is set once: '%s' was given
      after '%s'."""
      info = infoSpec % (partName, self.__part_name__)
      raise RuntimeError(' '.join(info.split()))
    self.__part_name__ = partName

  def setCuteSide(self, cuteSide: Any) -> None:
    """
    Tells this Ugly which cute object it stands behind.

    Required before 'getCuteSide'. The cute object is not kept alive by
    this. Calling it again replaces the cute object given before.

    Parameters
    ----------

    cuteSide : Any
      The cute object, as a 'QObject'. It must allow weak references,
      which every worktoy object does.
    """
    self.__cute_side__ = weakref.ref(cuteSide)

  def setDeleteRitual(self, ritualName: str) -> None:
    """
    Tells this Ugly that Python owns its C++ object, and which ritual
    removes it.

    Only for a copy nothing in C++ knows of. From here on the C++
    object is removed when this Ugly goes, which is when its cute
    object goes, or, when objects stand on it, once they are removed
    as well; see 'standOn'. It is not removed as the program ends. Call
    it after 'setAddress', once.

    Parameters
    ----------

    ritualName : str
      The ritual of the destructor of the class, as
      'ritual_ZN5QSizeD1Ev' for Qt's '~QSize()'.

    Raises
    ------

    TypeException
      'ritualName' is not text.

    MissingVariable
      'setAddress' or 'setPartName' has not been called on this Ugly.

    RuntimeError
      A delete ritual has been set on this Ugly already, also when
      'disown' was called since; see 'takeBack' for an object Qt hands
      back. Or the C++ object holds nothing any more, after
      'setEmptied': the delete ritual is set before.
    """
    if not isinstance(ritualName, str):
      raise TypeException('ritualName', ritualName, str)
    address = self.getAddress()
    partName = self.__part_name__
    if partName is None:
      raise MissingVariable(self, '__part_name__', str)
    if self.__delete_watch__ is not None:
      infoSpec = """A delete ritual has been set on the Ugly of the C++
      object at %s already. It is set once; after 'disown' the object
      is taken back by 'takeBack' alone, where Qt hands it back."""
      raise RuntimeError(' '.join((infoSpec % hex(address)).split()))
    self.__delete_ritual__ = ritualName
    #  The removal holds the name and the address, and not this Ugly,
    #  which it would otherwise keep from ever going.
    removal = dict(
        remove=functools.partial(
            Rituals.callFrom, partName, ritualName, address),
        holds=[True],
        under=[],
        reads=[],
    )  # type: Dict[str, Any]
    self.__removal__ = removal
    watch = weakref.finalize(self, Ugly._release, removal)
    watch.atexit = False
    self.__delete_watch__ = watch

  def setOurs(self) -> None:
    """
    Tells this Ugly that its C++ object is of a Cute++ class. One of the
    parts in '__telling_parts__' may tell of its end; see 'noteEnd'.

    Only for a C++ object Python made through a ritual that makes one
    of such a class, as every creating ritual of a class with functions
    Qt calls itself does. The cute side calls this as it makes the
    object; see 'CuteMixin._takeOver'. It cannot be taken back.
    """
    self.__is_ours__ = True
    if self.__part_name__ in Ugly.__telling_parts__ and (
        self.__part_name__ not in Ugly.__end_calls__):
      Ugly.startTelling(self.__part_name__)

  def noteTaken(self, partName: str, takeRitual: str, key: bytes) -> None:
    """
    Tells this Ugly that its C++ object was handed a function of Python
    for one function Qt calls itself, as 'paintEvent'. 'letGo' takes
    each one noted back from C++. The cute side calls this for every one
    it hands over; see 'CuteMixin._takeOver'.

    Parameters
    ----------

    partName : str
      The part of Qt the ritual belongs to: 'QtWidgets'.

    takeRitual : str
      The ritual that handed the function over, which hands over None in
      its place as well.

    key : bytes
      The function of Qt, as the ritual was told it.
    """
    #  Two threads may put something on one object at once.
    vars(self).setdefault('__taken_keys__', dict())[key] = (
        partName, takeRitual)

  def setEmptied(self, reason: str) -> None:
    """
    Tells this Ugly that its C++ object holds nothing any more, as C++
    leaves an object it moved from: Qt's move constructor of
    QHttpServerResponder takes what the responder given held and leaves
    it reading through nothing in every function. The cute side calls
    this on the Ugly of the object moved from, once the ritual that
    moved from it has run.

    From here on 'getAddress', 'call' and 'disown' raise RuntimeError,
    naming the object and 'reason', before anything reaches C++. The
    removal of the C++ object is left as it was: the delete ritual of
    one Python owns still runs when this Ugly goes. It cannot be taken
    back, and it is set once.

    Parameters
    ----------

    reason : str
      Why the object holds nothing, said in the error, as "it was moved
      from by 'QHttpServerResponder(other)', and the one made then
      gives the answer".

    Raises
    ------

    TypeException
      'reason' is not text.

    MissingVariable
      'setAddress' has not been called on this Ugly: with no C++ object
      there is nothing to empty.

    RuntimeError
      The C++ object was emptied before, naming both reasons.
    """
    if not isinstance(reason, str):
      raise TypeException('reason', reason, str)
    if self.__cpp_address__ is None:
      raise MissingVariable(self, '__cpp_address__', int)
    if self.__emptied_reason__ is not None:
      infoSpec = """The C++ object at %s was emptied once already (%s),
      and is emptied once: '%s' was given after that."""
      info = infoSpec % (
          hex(self.__cpp_address__), self.__emptied_reason__, reason)
      raise RuntimeError(' '.join(info.split()))
    self.__emptied_reason__ = reason

  def removeNow(self, reason: str) -> None:
    """
    Removes the C++ object Python owns now, where it would go with this
    Ugly otherwise: at the end of a 'with' block, which is what the end of
    a block is in C++. Whatever keeps the removal back goes on doing so, see
    'standOn' and 'readFrom'. From here on 'getAddress', 'call' and 'disown'
    raise RuntimeError, as after 'setEmptied'.

    Parameters
    ----------

    reason : str
      Why there is no C++ object any more, said in the error, as "its 'with'
      block ended, and the lock was let go of".

    Raises
    ------

    RuntimeError
      It was removed or emptied before, or Python does not own it.
    """
    self._refuseEmptied()
    if self.__delete_watch__ is None or not self.isOwned():
      raise RuntimeError(
          'Python does not own the C++ object at %s, and removes none but '
          'its own.' % hex(self.getAddress()))
    self.setEmptied(reason)
    self.__delete_watch__()

  def endLoan(self, reason: str) -> None:
    """
    Tells this Ugly that the C++ object it stands for was lent by Qt for a
    call that has ended, and that nobody copied: it is emptied, see
    'setEmptied', and 'Ugly.at' finds it no more, as C++ makes another
    object at the same address the next time. One emptied before keeps the
    reason it had.

    Parameters
    ----------

    reason : str
      As for 'setEmptied'.
    """
    if not self.isEmptied():
      self.setEmptied(reason)
    address = self.__cpp_address__
    if type(self).__by_address__.get(address, None) is self:
      del type(self).__by_address__[address]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says where the C++ object is, or that no address is set yet."""
    clsName = type(self).__name__
    if self.__cpp_address__ is None:
      return '<%s with no address yet>' % clsName
    where = hex(self.__cpp_address__)
    return '<%s of the C++ object at %s>' % (clsName, where)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refuseEmptied(self) -> None:
    """
    Raises for a C++ object that holds nothing any more, naming it, the
    class of its cute side where that is still there, and the reason
    'setEmptied' was given; does nothing for any other.

    Raises
    ------

    RuntimeError
      'setEmptied' was called on this Ugly.
    """
    if self.__emptied_reason__ is None:
      return
    cuteSide = None
    if self.__cute_side__ is not None:
      cuteSide = self.__cute_side__()
    if self.__ended_by_qt__:
      infoSpec = """Qt has removed the C++ object at %s that this%s stood
      for, as it does with what it is in, or belongs to: a scene removes its
      items, and a view and a model theirs. It stands for nothing any
      more."""
      named = '' if cuteSide is None else " '%s'" % type(cuteSide).__name__
      info = infoSpec % (hex(self.__cpp_address__), named)
      raise RuntimeError(' '.join(info.split()))
    named = 'C++ object at %s' % hex(self.__cpp_address__)
    if cuteSide is not None:
      named = '%s of a %s' % (named, type(cuteSide).__name__)
    infoSpec = """The %s holds nothing any more: %s. Every function of
    it would read through nothing, so it is neither called nor handed to
    C++ any more; only its removal is left."""
    info = infoSpec % (named, self.__emptied_reason__)
    raise RuntimeError(' '.join(info.split()))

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

  @classmethod
  def at(cls, address: int) -> Ugly:
    """
    Gives the Ugly standing for the C++ object at an address.

    Use it on an address a ritual returned, to get from C++ back to the
    Python side: 'Ugly.at(address).getCuteSide()'.

    Parameters
    ----------

    address : int
      An address a ritual returned.

    Returns
    -------

    Ugly
      The one Ugly whose 'setAddress' was given that address.

    Raises
    ------

    LookupError
      No Ugly stands for that address. Either C++ created the object
      itself, or the cute object that stood for it no longer exists, or
      Qt has removed the object an Ugly stood for there, and what is at
      the address now is another one.
    """
    try:
      ugly = cls.__by_address__[address]
    except KeyError as keyError:
      infoSpec = """No Ugly stands for the C++ object at %s. Either C++
      created that object itself, or its cute object no longer exists."""
      info = ' '.join((infoSpec % hex(address)).split())
      raise LookupError(info) from keyError
    if ugly.isGone():
      infoSpec = """Qt has removed the C++ object an Ugly stood for at
      %s. What is there now is another object."""
      raise LookupError(' '.join((infoSpec % hex(address)).split()))
    return ugly

  @classmethod
  def sideAt(cls, address: Optional[int]) -> Any:
    """
    Gives the cute object standing for a C++ object at an address, or
    None where none does, or where the one that did is gone. Unlike 'at'
    it asks Qt nothing and raises nothing: whoever asks wants to know
    whether a cute object was there before.
    """
    ugly = cls.__by_address__.get(address, None)
    if ugly is None or ugly.__cute_side__ is None:
      return None
    return ugly.__cute_side__()

  @classmethod
  def isGoneAt(cls, address: int) -> bool:
    """
    Says whether an Ugly stands at an address for a C++ object Qt has
    removed since.

    Use it on an address that may be old, as one a QVariant holds: a
    ritual gives the address of an object that is there, and an address
    kept in a box of Qt's may be that of an object long removed, which
    nothing but the Ugly that watched it can tell.

    Parameters
    ----------

    address : int
      An address of a C++ object.

    Returns
    -------

    bool
      True where an Ugly stood for an object at the address and Qt has
      removed that object. False where the object is there, and where no
      Ugly stands for the address: then nothing can tell.
    """
    ugly = cls.__by_address__.get(address, None)
    if ugly is None:
      return False
    return True if ugly.isGone() else False

  def watch(self) -> None:
    """
    Has Qt watch the C++ object, so that this Ugly knows when Qt has
    removed it.

    Only for a C++ object that is a QObject: nothing else can be
    watched, and trying ends the program. Call it after 'setAddress',
    once. It makes a C++ QPointer of the object, which Python owns: it
    is removed when this Ugly goes, and not as the program ends.

    Raises
    ------

    MissingVariable
      'setAddress' has not been called on this Ugly.

    RuntimeError
      This Ugly has its C++ object watched already. Or the C++ object
      holds nothing any more, after 'setEmptied'.
    """
    address = self.getAddress()
    if self.__watcher_address__ is not None:
      infoSpec = """Qt already watches the C++ object at %s for this
      Ugly."""
      raise RuntimeError(' '.join((infoSpec % hex(address)).split()))
    watcher = Rituals.callFrom('QtCore', self.__watch_make_ritual__, address)
    self.__watcher_address__ = watcher
    dropRitual = self.__watch_drop_ritual__
    removal = weakref.finalize(
        self, Rituals.callFrom, 'QtCore', dropRitual, watcher)
    removal.atexit = False

  def addPartAddress(self, address: int) -> None:
    """
    Tells this Ugly one more address its C++ object is known by, and
    lets 'Ugly.at' find it by that address as well.

    A C++ object of a class built on more than one class holds one
    part for each of them, and C++ hands out the address of a part
    where it means the object: a function giving a 'QPaintDevice *'
    gives the address of that part of a QWidget. The cute side adds
    the address of each such part, so that the address leads back to
    the one cute object. 'getAddress' still gives the address
    'setAddress' was given.

    Parameters
    ----------

    address : int
      The address of one part of the C++ object, as the ritual that
      asks C++ for it returned it. It may be the address 'setAddress'
      was given, when the part begins where the object begins.

    Raises
    ------

    TypeException
      'address' is not an 'int'.

    ValueError
      'address' is zero or negative, which is no place in memory.

    MissingVariable
      'setAddress' has not been called on this Ugly.
    """
    if isinstance(address, bool) or not isinstance(address, int):
      raise TypeException('address', address, int)
    if address <= 0:
      infoSpec = """An address is a positive whole number, but received
      %d."""
      raise ValueError(' '.join((infoSpec % address).split()))
    if self.__cpp_address__ is None:
      raise MissingVariable(self, '__cpp_address__', int)
    type(self).__by_address__[address] = self
    self.__part_addresses__ = (*self.__part_addresses__, address)

  @staticmethod
  def startTelling(partName: str) -> None:
    """
    Hands the target file of a part the function to tell of the end of an
    object that is no QObject, once; see 'noteEnd'. It is taken back as
    Python ends; see 'stopTelling'. Written by hand on 2026-12-23 (the
    ledger's P223).
    """
    with Ugly.__telling_lock__:
      if partName in Ugly.__end_calls__:
        return
      call = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(Ugly.noteEnd)
      Rituals.callFrom(partName, 'ritual_cute_tell_ends',
                       ctypes.cast(call, ctypes.c_void_p).value)
      if not Ugly.__end_calls__:
        Rituals.noteFinalizer(Ugly.noteEnd)
        #  Before what the first QObject made has run at the end, or else
        #  after it; see 'endTaken'.
        atexit.register(Ugly.stopTelling)
      Ugly.__end_calls__[partName] = call
      Rituals.startOrders(partName)

  def haveTell(self, qtClass: str) -> bool:
    """
    Has C++ tell of the end of an object Python did not make, as the item of
    'QListWidget.addItem('a')', from here on, as one Python made does; see
    'noteEnd' and the ritual files 'cute_ends.cpp'. Written by hand on
    2026-12-23 (the ledger's P223).

    Parameters
    ----------

    qtClass : str
      The class of Qt it is of, as 'QListWidgetItem': one that has a ritual
      for this.

    Returns
    -------

    bool
      Whether it tells. One of a class that C++ code built on the class of Qt
      does not.
    """
    partName = self.__part_name__
    if partName not in Ugly.__end_calls__:
      Ugly.startTelling(partName)
    self.__tells_end__ = Rituals.callFrom(
        partName, 'ritual_cute_have_tell_%s' % qtClass, self.__cpp_address__)
    return self.__tells_end__

  @staticmethod
  def stopTelling() -> None:
    """Python ends: takes the functions to tell of an end back from C++,
    but where QObjects are still removed: 'endTaken' does it then."""
    from ..cute import CuteMixin
    if not CuteMixin.__finish_noted__ or Ugly.__taken_ended__:
      for partName in Ugly.__end_calls__:
        Rituals.callFrom(partName, 'ritual_cute_tell_ends', None)
      Rituals.stopOrders()

  @staticmethod
  def noteEnd(address: int) -> None:
    """
    C++ removes an object that is no QObject and that Python made, as a
    QGraphicsItem goes with its scene and a QTreeWidgetItem with its tree:
    the destructor of its Cute++ class calls this, on the thread that runs
    it. The Ugly standing for it, where one still does, stands for nothing
    from here on, and every use of it raises 'RuntimeError'; its removal is
    done. Where Qt's own destructor, which runs after this, hands the address
    to a slot once more, 'endedAt' gives it. Written by hand on 2026-12-23
    (the ledger's P223).

    Parameters
    ----------

    address : int
      The address of the object.
    """
    try:
      EndMark.noteEnd(address)
      if address in Ugly.__laid_items__:
        Ugly.dropLaid(address)
      ugly = Ugly.__by_address__.get(address, None)
      if ugly is None:
        Ugly.__ended_by_address__.pop(address, None)
      else:
        ugly.endByQt()
      for twin in Ugly.__made_beside__.pop(address, ()):
        other = twin()
        if other is not None and other is not ugly:
          other.endByQt()
    except BaseException as exception:
      Rituals.keepException(exception)

  def endByQt(self) -> None:
    """Tells this Ugly that Qt has removed its C++ object; see 'noteEnd'.
    What its removal by Python held back is let go of as the Ugly goes."""
    if self.__removal__ is not None:
      self.__removal__['remove'] = Ugly._removedBefore
    self.__delete_ritual__ = None
    for each in (self.__cpp_address__, *self.__part_addresses__):
      if type(self).__by_address__.get(each, None) is self:
        del type(self).__by_address__[each]
      Ugly.__ended_by_address__[each] = self
    if not self.isEmptied():
      self.__ended_by_qt__ = True
      self.setEmptied('Qt has removed it')

  @staticmethod
  def endedAt(address: int) -> Any:
    """Gives the cute object whose C++ object Qt removed last at an address,
    or None where the program holds none. Only for an address of an object
    that is being removed: what is there later is another one."""
    ugly = Ugly.__ended_by_address__.get(address, None)
    return None if ugly is None else ugly._liveSide()

  @staticmethod
  def heldAt(address: int) -> Any:
    """Gives the cute object the program holds of a QObject that is being
    removed at an address, or None where it holds none. Only while that one
    goes, as for 'endedAt'. Written by hand on 2026-12-23 (the ledger's
    P245)."""
    ugly = Ugly.__by_address__.get(address, None)
    return None if ugly is None else ugly._liveSide()

  @staticmethod
  def _removedBefore() -> None:
    """What is run in the place of a delete ritual once Qt has removed the
    C++ object: nothing."""

  def disown(self) -> None:
    """
    Tells this Ugly that Python no longer owns its C++ object. From
    here on the C++ object is left as it is when this Ugly goes.

    The cute side calls this when it hands the address to Qt as an
    address: Qt may keep the object, and may remove it itself. It is
    taken back only where Qt hands the object back for good; see
    'takeBack'. A watched QObject is from here on held by Qt,
    so its cute side is kept alive; see 'keepCuteSide'. On any other
    Ugly whose C++ object Python does not own it does nothing.

    What the object stands on is from here on never removed by Python
    either: Qt may keep the object, which reads it; see 'standOn'.

    Raises
    ------

    RuntimeError
      The C++ object holds nothing any more, after 'setEmptied'. Nothing
      is changed: Python goes on removing it where it owns it.
    """
    self._refuseEmptied()
    if self.__delete_watch__ is not None:
      self.__delete_watch__.detach()
    self.__delete_ritual__ = None
    if self.isWatched():
      self.keepCuteSide()

  def takeBack(self, ritualName: str) -> None:
    """
    Tells this Ugly that Python owns its C++ object again, and which
    ritual removes it: for an object Qt held and has handed back for
    good, as 'QTreeWidgetItem::takeChild' gives the item it took out of
    the tree to the caller, who removes it in C++. From here on the C++
    object is removed when this Ugly goes, as after 'setDeleteRitual';
    handed to Qt again, it is disowned again, by 'disown'.

    The cute side calls this once the ritual that took the object out
    of Qt's hands has run, and only where Qt's own words say the caller
    owns what comes back: nothing here can ask Qt whether it still
    holds an object that is no QObject. So 'disown' is taken back by
    this alone, and 'setDeleteRitual' goes on refusing an Ugly that had
    a delete ritual before.

    On an Ugly whose C++ object Python owns it does nothing. What the
    object stood on before 'disown' stays out of Python's removal; see
    'standOn'.

    Parameters
    ----------

    ritualName : str
      The ritual of the destructor of the class, as 'setDeleteRitual'
      takes it.

    Raises
    ------

    TypeException
      'ritualName' is not text.

    MissingVariable
      'setAddress' or 'setPartName' has not been called on this Ugly.

    RuntimeError
      Qt watches the C++ object: a QObject is removed by Qt, by its
      parent or by 'deleteLater', and never by a ritual Python runs. Or
      the C++ object holds nothing any more, after 'setEmptied'.
    """
    if not isinstance(ritualName, str):
      raise TypeException('ritualName', ritualName, str)
    self._refuseEmptied()
    if self.isWatched():
      infoSpec = """The C++ object at %s is a QObject Qt watches: Qt
      removes it, by its parent or by 'deleteLater', so Python does not
      take it back to remove it by '%s'."""
      info = infoSpec % (hex(self.getAddress()), ritualName)
      raise RuntimeError(' '.join(info.split()))
    if self.isOwned():
      return
    #  The watch 'disown' detached is let go of: 'setDeleteRitual' makes
    #  a new one, with a removal of its own.
    self.__delete_watch__ = None
    self.setDeleteRitual(ritualName)

  def settleIn(self, holder: Ugly) -> None:
    """Called once the call has run that handed the C++ object, which is no
    QObject, to the object 'holder' stands for: does nothing here; see
    'SoughtUgly.settleIn'."""

  def standOn(self, other: Ugly) -> None:
    """
    Tells this Ugly that its C++ object reads the C++ object of 'other'
    for as long as it lives, its removal included. Qt's iterator does
    so with the iterable it was given by ('QBaseIterator::m_iterable'):
    its destructor asks the iterable how to remove what it holds.

    From here on the C++ object of 'other' is removed only after the
    C++ object of this Ugly, whichever of the two Uglies goes first.
    Python's collector takes objects in a cycle in an order of its own,
    and runs the watch of each Ugly it takes in that order, so no
    reference of Python can order the two: the removal of 'other' waits
    instead, held back by this one until it is removed; see '_release'.
    A cute object holds the cute object its C++ object stands on as
    well, for the uses before; see 'CuteMixin._standOn'.

    Only for a C++ object Python owns: one Python does not own is
    removed by Qt when it sees fit, which nothing here can put in order.
    When Python does not own the C++ object of 'other', nothing is held
    back: Python never removes that one.

    Parameters
    ----------

    other : Ugly
      The Ugly of the C++ object this one reads.

    Raises
    ------

    TypeException
      'other' is not an 'Ugly'.

    ValueError
      'other' is this Ugly: an object standing on itself would never be
      removed.

    RuntimeError
      Python does not own the C++ object of this Ugly, or no longer
      does, after 'disown'.
    """
    if not isinstance(other, Ugly):
      raise TypeException('other', other, Ugly)
    if other is self:
      infoSpec = """The C++ object at %s cannot stand on itself: it would
      never be removed."""
      raise ValueError(' '.join((infoSpec % hex(self.getAddress())).split()))
    if not self.isOwned():
      infoSpec = """The C++ object at %s is not Python's own, so Python
      cannot remove it before the C++ object it stands on: Qt removes it
      when it sees fit."""
      info = infoSpec % hex(self.getAddress())
      raise RuntimeError(' '.join(info.split()))
    if not other.isOwned():
      return
    other.__removal__['holds'].append(False)
    self.__removal__['under'].append(other.__removal__)

  def readFrom(self, other: Ugly) -> None:
    """
    Tells this Ugly that its C++ object goes on reading the QObject of
    'other', as a QPainter reads the QWidget it paints on. Qt removes
    that when it sees fit, and tells: from then on this one is neither
    used nor removed; see 'getAddress'. Until 'stepOff'.

    Only for a C++ object Python owns, and a QObject Qt watches, or what
    writes a device itself, as a QSvgGenerator, see 'readDevices'; does
    nothing for any other, where nobody can tell.
    """
    if not self.isOwned() or not (
        other.isWatched() or other.__devices_read__):
      return
    self.__removal__['reads'].append(other)

  def readDevices(self, *others: Ugly) -> None:
    """
    Tells this Ugly which QIODevices its C++ object goes on reading or
    writing, in the place of those told of before, as a QTextStream does:
    once Qt has removed one of them, with its parent or after 'deleteLater',
    this one is neither used nor removed; see 'getAddress'. A QObject, as a
    QPdfWriter, Qt removes all the same, and it can be asked to; see
    'isCutOff'. Written by hand on 2026-12-23 (the ledger's P251).
    """
    watched = [other for other in others if other.isWatched()]
    if self.isOwned():
      self.__removal__['reads'] = watched
    else:
      self.__devices_read__ = watched

  def isCutOff(self) -> bool:
    """Says whether Qt has removed a device the C++ object, a QObject, goes
    on writing; see 'readDevices'."""
    for other in self.__devices_read__ or ():
      if other.isGone():
        return True
    return False

  def stepOff(self) -> None:
    """
    Tells this Ugly that its C++ object reads nothing any more of what it
    was told to stand on or to read from, as a QPainter after 'end'
    reads its device no more: none of that waits for it from here on,
    and one whose Ugly went already is removed now. Does nothing for a
    C++ object Python never owned. See 'standOn' and 'readFrom'.
    """
    removal = self.__removal__
    if removal is None:
      return
    under, removal['under'], removal['reads'] = removal['under'], [], []
    Ugly._releaseAll(under)

  def keepCuteSide(self) -> None:
    """
    Keeps the cute side alive, and this Ugly with it, until Qt removes
    the C++ object. Qt holds the object, through a parent or a function
    that took its address, and may call on it a function the program
    wrote anew, or hand it back: the cute side that answers is the one
    the program made, with all it holds. Only for a watched QObject; a
    second call does nothing. Each call lets go of the cute sides kept
    whose C++ objects Qt has removed since, and of those kept only for
    what has become a child of them; see 'releaseGone'. Where the C++
    object has a parent, the cute side of the parent holds it; see
    '_keepWhereHeld'.

    Raises
    ------

    MissingVariable
      'setCuteSide' has not been called on this Ugly.
    """
    type(self).releaseGone()
    self.__kept_for__ = None
    self._keepWhereHeld()

  def noteLetGo(self) -> None:
    """Tells this Ugly that the program alone holds the cute side, and
    that 'CuteMixin._letGoOf' lets go of the C++ object as it goes: the
    cute side lives as long as the C++ object, and may hold those of its
    children; see '_findHolder'."""
    self.__let_go_noted__ = True

  def _liveSide(self) -> Any:
    """Gives the cute side, or None where it is gone, or not set."""
    if self.__cute_side__ is None:
      return None
    return self.__cute_side__()

  def _isCalledNow(self) -> bool:
    """Says whether a function of the C++ object is being called by Python in
    this thread, by a look at the calls that have not returned; see
    'isGoingAt', which asks for it where a program lost an object alone."""
    frame, call = sys._getframe(), Ugly.call.__code__
    while frame is not None:
      if frame.f_code is call and frame.f_locals.get('self', None) is self:
        return True
      frame = frame.f_back
    return False

  def _lasts(self) -> bool:
    """Says whether the cute side lives as long as the C++ object: kept,
    or held by the program alone, which lets go of both at once."""
    return True if self.isKept() or self.__let_go_noted__ else False

  def _keepWhereHeld(self, going: Optional[int] = None) -> None:
    """
    Keeps the cute side where Qt holds the C++ object. The cute side of
    its parent holds it, where that lives as long as the parent: Python's
    collector then sees a circle the program makes through it, as a child
    naming its window, or a lambda of a button calling the window, and
    takes it all once nothing else holds the window. One with no parent,
    or whose parent is 'going', the address of a QObject whose cute side
    goes now, is held by the cute sides of the QObjects using it, as a
    model by those of its views, where none of them is 'going'; see
    '_findUsers'. Any other is kept by this class until Qt removes the
    C++ object.
    """
    from ..cute import Signal
    side = self._liveSide()
    if side is None:
      return
    Ugly.__holding_now__ += 1
    try:
      found = self._findHolder(going)
      if found is None:
        users = self._findUsers(going)
        if users is not None:
          self._noteKept()
          self._holdByUsers(users, side)
          return
        if self.__kept_side__ is None:
          self._startKeeping()
        self._unhold()
        self._unuse()
        Signal.senderLoose(self.getAddress(), side)
        return
      holderUgly, holderSide = found
      if self.__holder_ugly__ is holderUgly:
        return
      self._noteKept()
      self._holdIn(holderUgly, holderSide, side)
    finally:
      Ugly.__holding_now__ -= 1

  def _findHolder(
      self, going: Optional[int]) -> Optional[Tuple[Any, Any]]:
    """
    Gives the Ugly and the cute side of the parent of the C++ object,
    made to live as long as the parent, or None where it has no parent,
    or where 'going' is its parent. The cute side of a parent Qt made is
    made here where none stands for it, and kept; see 'keepCuteSide'. A
    parent already being placed, in a loop Qt calls undefined, gives
    None: such a one is kept by this class.
    """
    address = self.getAddress()
    parent = Ugly._parentAt(address)
    if not parent or parent in (going, address):
      return None
    if parent in Ugly.__placing__:
      return None
    ugly = Ugly.__by_address__.get(parent, None)
    side = None
    if ugly is not None and not ugly.isGone():
      side = ugly._liveSide()
    if side is None:
      from ..QtCore import QObject
      side = QObject._cuteAt(parent)
      if side is None:
        #  It goes this very moment, in another thread.
        return None
      ugly = side.uglySide
    if ugly.isEmptied():
      return None
    if not ugly._lasts():
      Ugly.__placing__.add(address)
      try:
        ugly.keepCuteSide()
      finally:
        Ugly.__placing__.discard(address)
    return ugly, side

  def _findUsers(
      self, going: Optional[int]) -> Optional[Dict[int, Tuple[Any, Any]]]:
    """
    Gives the Ugly and the cute side of each QObject using the C++
    object, as the views of a model, under its address, each made to
    live as long as its QObject; see '__kept_for__'. None where nothing is
    known to use it, where one of them is 'going', where Qt has removed
    one, or where one is being placed now. The cute side of a user Qt
    made is made here where none stands for it, and kept; see
    '_findHolder'.
    """
    if not self.__kept_for__:
      return None
    address, out = self.__cpp_address__, dict()
    for user in {user for user, _ in self.__kept_for__}:
      if user in (going, address) or user in Ugly.__placing__:
        return None
      if user not in Ugly.__user_watchers__ or Ugly._isUserGone(user):
        return None
      ugly = Ugly.__by_address__.get(user, None)
      side = None if ugly is None else ugly._liveSide()
      if side is None:
        from ..QtCore import QObject
        side = QObject._cuteAt(user)
        ugly = side.uglySide
      if ugly.isEmptied():
        return None
      if not ugly._lasts():
        Ugly.__placing__.add(address)
        try:
          ugly.keepCuteSide()
        finally:
          Ugly.__placing__.discard(address)
      out[user] = (ugly, side)
    return out

  def _holdSide(
      self, holderSide: Any, address: int, ugly: Any, side: Any) -> None:
    """Has the cute side of this Ugly, 'holderSide', hold the cute side
    of another, at an address, and notes its Ugly; once 'holderSide' goes,
    '_holderGone' keeps each it held where it is held then."""
    sides = vars(holderSide).get('__held_sides__', None)
    if sides is None:
      sides = dict()
      object.__setattr__(holderSide, '__held_sides__', sides)
    sides[address] = side
    if self.__held_uglies__ is None:
      self.__held_uglies__ = dict()
      going = weakref.finalize(holderSide, Ugly._holderGone, self)
      going.atexit = False
    self.__held_uglies__[address] = ugly

  def _dropSide(self, address: int, ugly: Any, side: Any) -> None:
    """Has the cute side of this Ugly hold the cute side of another, at
    an address, no more; see '_holdSide'."""
    held = self.__held_uglies__
    if held is not None and held.get(address, None) is ugly:
      del held[address]
    holderSide, sides = self._liveSide(), None
    if holderSide is not None:
      sides = vars(holderSide).get('__held_sides__', None)
    if sides is not None and side is not None:
      if sides.get(address, None) is side:
        del sides[address]

  def _holdByUsers(
      self, users: Dict[int, Tuple[Any, Any]], side: Any) -> None:
    """
    Has the cute side of each QObject using this one hold the cute side,
    in the place of this class or of a parent, as each view of a model
    holds the model: Python's collector then sees a circle the program
    makes through it, as a model naming the window of its view. Each
    user's Ugly notes this one, and once its cute side goes,
    '_holderGone' keeps this one where it is held then. What the sender
    of a signal held until now of the functions connected to it is held
    by its cute side from here on; see 'Signal.senderHeld'.
    """
    from ..cute import Signal
    address = self.__cpp_address__
    self._unhold()
    holding = self.__users_holding__ or dict()
    for user in [user for user in holding if user not in users]:
      holding.pop(user)._dropSide(address, self, side)
    for user, (userUgly, userSide) in users.items():
      if holding.get(user, None) is not userUgly:
        userUgly._holdSide(userSide, address, self, side)
        holding[user] = userUgly
    self.__users_holding__ = holding
    if self.__kept_side__ is not None:
      if Ugly.__kept_uglies__.get(address, None) is self:
        del Ugly.__kept_uglies__[address]
      self.__kept_side__ = None
    Ugly.__held_index__[address] = self
    if not Ugly.__collect_noted__:
      Ugly.__collect_noted__ = True
      gc.callbacks.append(Ugly._beforeCollect)
    Signal.senderHeld(address, side)

  def _unuse(self) -> None:
    """Has the cute side of each QObject using this one hold it no more;
    see '_holdByUsers'."""
    holding, self.__users_holding__ = self.__users_holding__, None
    if not holding:
      return
    address = self.__cpp_address__
    Ugly.__holding_now__ += 1
    try:
      if self.__holder_ugly__ is None:
        if Ugly.__held_index__.get(address, None) is self:
          del Ugly.__held_index__[address]
      mine = self._liveSide()
      for userUgly in holding.values():
        userUgly._dropSide(address, self, mine)
    finally:
      Ugly.__holding_now__ -= 1

  def _holdIn(self, holderUgly: Any, holderSide: Any, side: Any) -> None:
    """
    Has the cute side of the parent hold the cute side, in the place of
    this class or of another parent. The parent's Ugly notes this one,
    and once its cute side goes, '_holderGone' keeps each it held where
    Qt holds it then. Before each collection of Python's, the children
    Qt has given another parent since are held by that one; see
    '_beforeCollect'. What the sender of a signal held until now of the
    functions connected to it is held by its cute side from here on; see
    'Signal.senderHeld'.
    """
    from ..cute import Signal
    address = self.getAddress()
    self._unuse()
    holderUgly._holdSide(holderSide, address, self, side)
    self._unhold()
    if self.__kept_side__ is not None:
      if Ugly.__kept_uglies__.get(address, None) is self:
        del Ugly.__kept_uglies__[address]
      self.__kept_side__ = None
    self.__holder_ugly__ = holderUgly
    self.__held_in__ = holderUgly.getAddress()
    Ugly.__held_index__[address] = self
    if not Ugly.__collect_noted__:
      Ugly.__collect_noted__ = True
      gc.callbacks.append(Ugly._beforeCollect)
    Signal.senderHeld(address, side)

  def _unhold(self) -> None:
    """Has the cute side of the parent that held the cute side hold it
    no more; see '_holdIn'."""
    holderUgly, address = self.__holder_ugly__, self.__cpp_address__
    if holderUgly is None:
      return
    Ugly.__holding_now__ += 1
    try:
      self.__holder_ugly__ = self.__held_in__ = None
      if Ugly.__held_index__.get(address, None) is self:
        del Ugly.__held_index__[address]
      holderUgly._dropSide(address, self, self._liveSide())
    finally:
      Ugly.__holding_now__ -= 1

  def _startKeeping(self) -> None:
    """Holds the cute side until '_endKeeping', and has C++ note the end
    of the C++ object."""
    self._noteKept()
    self.__kept_side__ = self.getCuteSide()
    Ugly.__kept_uglies__[self.getAddress()] = self

  def _noteKept(self) -> None:
    """
    Has C++ note the C++ QObject, once, to tell 'releaseGone' when Qt has
    removed it. C++ makes the next object where one was before: what stood
    at the address is let go of here, as nothing would tell of it any more.
    """
    if self.__end_noted__:
      return
    self.__end_noted__ = True
    address = self.getAddress()
    before = Ugly.__kept_uglies__.get(address, None)
    if before is None:
      before = Ugly.__held_index__.get(address, None)
    if before is not None and before.isGone():
      before._endKeeping()
    if address in Ugly.__used_by__ and Ugly._isUserGone(address):
      Ugly.endUses(address)
    Rituals.callFrom('QtCore', self.__note_kept_ritual__, address)

  @classmethod
  def releaseGone(cls) -> None:
    """
    Lets go of each cute side kept whose C++ object Qt has removed, so
    Python can collect it, and of each kept only for what it has become a
    parent of since; see '_outlives'.

    Called wherever one more is kept until Qt removes it. C++ tells which
    ones they are, so it takes no longer where many are kept: of more than
    512, C++ looks at some in each call, and at the others in the next.
    """
    uses = cls.__used_by__
    while True:
      address = Rituals.callFrom('QtCore', cls.__next_gone_ritual__)
      if address is None:
        break
      ugly = cls.__kept_uglies__.get(address, None)
      if ugly is None:
        ugly = cls.__held_index__.get(address, None)
      if ugly is not None and ugly.isGone():
        ugly._endKeeping()
      if address in uses and cls._isUserGone(address):
        cls.endUses(address)
    while True:
      user = Rituals.callFrom('QtCore', cls.__next_over_ritual__)
      if user is None:
        break
      if user in uses and cls._isUserGone(user):
        cls.endUses(user)
      used = uses.get(user, dict())
      for key, ugly in list(used.items()):
        if ugly.isGone():
          used.pop(key, None)
        elif ugly._outlives(user):
          used.pop(key, None)
          ugly._endUse(user, key)

  def handOver(self, address: int) -> None:
    """
    Tells this Ugly that the call whose arguments are being gathered hands
    its C++ object to Qt, by an address that is its own or that of a part
    of it. It is disowned, see 'disown'. For a QObject that nothing kept
    until now, 'call' tells once Qt has run what it is kept for from
    there on; see '_settleHanded'. Where nobody does, as for a function
    of Qt that has no object, or where the call raises, it stays kept
    until Qt removes it. One that is no QObject is noted too: once the
    call has run, its cute side holds that of the object it was handed
    to, which may remove it with itself; see '_holdHanded'.
    """
    handed = Ugly.__handed_over__
    if handed:
      handed.pop(address, None)
    self._refuseEmptied()
    free = not self.isKept() or self.__kept_for__ is not None
    if not self.isWatched():
      self.__handed_ritual__ = self.__delete_ritual__
      self.disown()
      Ugly.__handed_loose__[address] = (
          threading.get_ident(), weakref.ref(self))
      return
    if not free:
      self.disown()
      return
    self.__kept_before__, self.__kept_for__ = self.__kept_for__, None
    self._startKeeping()
    handed[address] = (threading.get_ident(), weakref.ref(self))

  @staticmethod
  def takeLoose(*addresses: Any) -> List[Any]:
    """Gives the Ugly of each object that is no QObject 'handOver' noted
    in this thread under one of the addresses, and forgets the note, and
    every note of an Ugly that is gone."""
    loose, here, out = Ugly.__handed_loose__, threading.get_ident(), []
    for address in addresses:
      if isinstance(address, int) and address in loose:
        thread, held = loose.pop(address)
        ugly = held()
        if ugly is not None and thread == here:
          out.append(ugly)
    if len(loose) > Ugly.__loose_room__:
      #  Not at every call, where many are handed over at once, as the items
      #  of a long list (2026-12-23, the ledger's P223).
      for address, (_, held) in list(loose.items()):
        if held() is None:
          loose.pop(address, None)
      Ugly.__loose_room__ = max(256, 2 * len(loose))
    return out

  @staticmethod
  def giveBack(taken: List[Any]) -> None:
    """
    The call that handed these over was refused before Qt saw them, see
    'Rituals.wasRefused': each is what it was before 'handOver'. Until
    2026-12-24 one that is no QObject was owned by nobody from then on, and
    a QObject was kept until Qt removed it. Written by hand on that day (the
    ledger's P278).

    Parameters
    ----------

    taken : List[Any]
      The Uglies 'takeHanded' and 'takeLoose' gave for the call.
    """
    for ugly in taken:
      if ugly.isGone() or ugly.isEmptied():
        continue
      if ugly.isWatched():
        ugly.keepFor()
        continue
      ritual, ugly.__handed_ritual__ = ugly.__handed_ritual__, None
      if ritual is not None:
        ugly.takeBack(ritual)

  def _holdHanded(self, taken: List[Any]) -> None:
    """
    Has the cute side of each object that is no QObject, handed over to
    this one by the call that ran, hold the cute side of this one, until
    it goes itself (the ledger's P188). Where this one is Python's to
    remove, as a parent item, a group or a layout a program made, it
    would take with it what it was handed, and a cute object the program
    still holds of that would stand for freed memory: Qt tells nothing of
    the end of an object that is no QObject. So this one stays while the
    program holds one of those. Taken back, as by 'takeChild', it still
    holds this one: that costs memory alone.
    """
    for ugly in taken:
      ugly.settleIn(self)
    holder = self.__cute_side__() if self.__cute_side__ else None
    if holder is None:
      return
    for ugly in taken:
      side = ugly.__cute_side__() if ugly.__cute_side__ else None
      if side is None or side is holder:
        continue
      held = vars(side).setdefault('__handed_to__', [])
      if not any(one is holder for one in held):
        held.append(holder)

  @staticmethod
  def takeHanded(*addresses: Any) -> List[Any]:
    """Gives the Ugly of each QObject 'handOver' noted in this thread
    under one of the addresses, and forgets the note."""
    handed, here, out = Ugly.__handed_over__, threading.get_ident(), []
    for address in addresses:
      if isinstance(address, int) and address in handed:
        thread, held = handed.pop(address)
        ugly = held()
        if ugly is not None and thread == here:
          out.append(ugly)
    return out

  def keepFor(self, user: Optional[int] = None, key: Any = None) -> None:
    """
    Tells what the cute side is kept for after 'handOver': what it was
    kept for before, and the QObject at the address 'user', which goes on
    using it, under a key naming the call. Where that is nothing at all
    Python alone holds it again, and it goes as the program lets go of
    it. Else the cute sides of the users hold it, where they can; see
    '_keepWhereHeld'.
    """
    needed = set(self.__kept_before__ or ())
    if user is not None:
      needed.add((user, key))
      Ugly.__used_by__[user][key] = self
      Rituals.callFrom(
          'QtCore', self.__note_use_ritual__, self.getAddress(), user)
    self.__kept_for__ = needed
    if not needed:
      self._endKeeping()
      return
    self._keepWhereHeld()

  def _endUse(self, user: int, key: Any) -> None:
    """The QObject at the address 'user' uses this one no more: where
    nothing else does, and no parent holds it, it is kept no more. Where
    others do, their cute sides hold it; see '_keepWhereHeld'."""
    if self.__kept_before__ is not None:
      self.__kept_before__.discard((user, key))
    if self.__kept_for__ is None:
      return
    self.__kept_for__.discard((user, key))
    if self.__kept_for__:
      if not self.isGone():
        self._keepWhereHeld()
      return
    if not self.isGone() and self.hasParent():
      self.__kept_for__ = None
      self._keepWhereHeld()
      return
    self._endKeeping()

  def _endKeeping(self) -> None:
    """Lets go of the cute side, which goes where the program holds it
    no more; see 'letGo'. The functions of its connections it held are
    handed back to 'Signal' while this call still holds it, so that a
    lambda on its 'destroyed' runs as Qt removes it."""
    from ..cute import Signal
    side = self._liveSide()
    self.__kept_for__ = None
    Ugly.__kept_uglies__.pop(self.__cpp_address__, None)
    self.__kept_side__ = None
    self._unhold()
    self._unuse()
    if side is not None and self.__cpp_address__ is not None:
      Signal.senderLoose(self.__cpp_address__, side)

  @staticmethod
  def _holderGone(holderUgly: Any) -> None:
    """
    The cute side of a QObject that held those of its children, or of
    what it used, went: each child is kept where Qt holds it from here on,
    by this class until Qt removes it, as Qt removes the parent soon, or
    by the cute side of another parent Qt gave it. One used is so where
    no other user's cute side holds it. One whose cute side went too, in
    a circle Python's collector took, has the functions the program wrote
    anew taken back from C++, and Qt's own run until Qt removes it, as for
    the parent; see 'letGo'.
    """
    held, holderUgly.__held_uglies__ = holderUgly.__held_uglies__, None
    if not held or sys.is_finalizing():
      return
    going = holderUgly.__cpp_address__
    Ugly.__holding_now__ += 1
    try:
      for address, ugly in held.items():
        users = ugly.__users_holding__
        if ugly.__holder_ugly__ is holderUgly:
          ugly.__holder_ugly__ = ugly.__held_in__ = None
        elif users and users.get(going, None) is holderUgly:
          del users[going]
          if users:
            continue
          ugly.__users_holding__ = None
        else:
          continue
        if Ugly.__held_index__.get(address, None) is ugly:
          del Ugly.__held_index__[address]
        if ugly.isGone() or ugly.isEmptied():
          continue
        if ugly._liveSide() is None:
          ugly._dropTaken()
          continue
        ugly._keepWhereHeld(going)
    finally:
      Ugly.__holding_now__ -= 1

  @staticmethod
  def _beforeCollect(phase: str, info: Dict[str, Any]) -> None:
    """
    Python's collector is about to look for what nothing holds; Python
    calls this as one of its 'gc.callbacks'. Each child Qt has given
    another parent since, without a word, as a layout set on a widget
    moves its widgets, is held by the cute side of that one first, so
    that nothing still in use goes with the cute side of the one before;
    see 'settleMoves'. One started in the middle of a change of what
    holds a cute side leaves the moves to the next.
    """
    if phase != 'start' or Ugly.__holding_now__ or sys.is_finalizing():
      return
    if Ugly.__held_index__ or Ugly.__kept_uglies__:
      Ugly.settleMoves()

  @classmethod
  def settleMoves(cls) -> None:
    """Holds the cute side of each one kept whose C++ object Qt has
    given another parent since, without a word, by the cute side of that
    one, or keeps it by this class where it has none; see
    '_keepWhereHeld'. C++ tells which ones they are."""
    cls.__holding_now__ += 1
    try:
      while True:
        address = Rituals.callFrom('QtCore', cls.__next_moved_ritual__)
        if address is None:
          break
        ugly = cls.__kept_uglies__.get(address, None)
        if ugly is None:
          ugly = cls.__held_index__.get(address, None)
        if ugly is None or not ugly.isKept() or ugly.isEmptied():
          continue
        if not ugly.isGone():
          ugly._keepWhereHeld()
    finally:
      cls.__holding_now__ -= 1

  def _outlives(self, user: int) -> bool:
    """Says whether the QObject at an address is this one, or goes with
    it as a child of it or of its children: what that uses of this one
    needs no keeping."""
    mine, other = self.getAddress(), user  # type: int, Optional[int]
    while other:
      if other == mine:
        return True
      other = Ugly._parentAt(other)
    return False

  def _noteUser(self, user: int) -> None:
    """This one, at the address 'user', goes on using another QObject:
    has 'endUses' called as Qt removes it."""
    self._noteKept()
    if user not in Ugly.__used_by__:
      Ugly.__used_by__[user] = dict()
      Ugly.__user_watchers__[user] = Rituals.callFrom(
          'QtCore', Ugly.__watch_make_ritual__, user)
      self.getCuteSide()._tellEnd(Ugly.endUses, user)

  def settleMade(self, taken: List[Any]) -> None:
    """
    Qt has made the C++ object of this Ugly, a QObject, with each QObject
    of 'taken' beside its parent, as 'QCompleter(model)' is made with its
    model. Tells each what it is kept for from here on, as '_settleHanded'
    does after a call:

    - Qt has given it a parent, as 'QProxyStyle(style)' gives the style
      the proxy: it is kept until Qt removes it, held by that parent.
    - Else this one goes on using it, as a completer its model: it is kept
      until Qt removes this one, held by the cute side of this one where
      that can hold it, as 'setModel' keeps a model.

    A class whose object hands it on to others that may outlive it, as a
    QQmlComponent its engine to what it creates, gives it to Qt for good
    in the place of this; see 'CuteMixin._giveAddress'. Called once the
    cute side is set and kept. Its parent, or an ancestor, as the state
    of 'QSignalTransition(sender, signal, state)', is not among them: a
    child does not keep its parent, which Python may hold alone, and that
    is settled as the C++ object is made, before the parent's cute side
    is made to hold the child.

    Parameters
    ----------

    taken : List[Any]
      The Uglies of what the ritual making the C++ object was handed; see
      'takeHanded'.
    """
    user, stays = self.getAddress(), False
    for other in taken:
      if other.isGone():
        continue
      if other.hasParent():
        stays = True
        other._keepWhereHeld()
      else:
        self._noteUser(user)
        other.keepFor(user, ('__init__', other.getAddress()))
    if stays:
      Ugly.releaseGone()

  def _refuseCircle(
      self,
      args: Tuple[Any, ...],
      taken: List[Any],
      ritualName: str,
  ) -> None:
    """
    Looks whether Qt may be handed some objects to put inside of this one: it
    goes around for ever, or ends the program, where this one is inside of
    one of them, or is it, as in 'area.setWidget(window)' with the area in
    the window. The very widget a layout is for Qt refuses itself, with a
    warning. Written by hand on 2026-12-23 (the ledger's P231). So is a model
    that shows what this one has, as the source of this one (P241). And so is
    a part that Qt made for its own inside of a widget, as the viewport of a
    view as the widget of a cell: it has what is put there inside of itself
    (2026-12-24, P274).

    Parameters
    ----------

    args : Tuple[Any, ...]
      What the ritual takes after the address of this one.

    taken : List[Any]
      The Uglies of what was handed over among them, which Qt is not handed
      after all where one is refused.

    ritualName : str
      The ritual about to be called.

    Raises
    ------

    ValueError
      One may not be put there.
    """
    from ..QtCore import QAbstractItemModel, QObject
    side = self._liveSide()
    ritual, more = 'ritual_cute_model_shows', ()
    infoSpec = """A %s cannot be a source of this %s: it is this very one, or
    shows what this one has, and Qt would go around for ever."""
    if not isinstance(side, QAbstractItemModel):
      from ..QtWidgets import QLayout, QWidget
      if not isinstance(side, (QWidget, QLayout)):
        return
      ritual = 'ritual_cute_object_is_above'
      more = (isinstance(side, QLayout),)
      infoSpec = """A %s cannot be put inside of this %s: it is this very
      one, or this one is inside of it, and Qt would go around for ever."""
    for address in args:
      if type(address) is not int:
        continue
      other = Ugly.__by_address__.get(address, None)
      if other is None or not isinstance(other._liveSide(), QObject):
        continue
      if not Rituals.callFrom(
          'QtCore', ritual, address, int(self.getAddress()), *more):
        if more != (False,) or 'setViewport' in ritualName or (
            not Ugly._isInnerPart(other._liveSide(), side)):
          continue
        infoSpec = """This %s is a part of the %s that Qt made for its own,
        and is nothing to put inside of it."""
      for ugly in taken:
        ugly.keepFor()
      info = infoSpec % (
          type(other._liveSide()).__name__, type(side).__name__)
      raise ValueError(' '.join(info.split()))

  @staticmethod
  def _isInnerPart(part: Any, whole: Any) -> bool:
    """Says whether something is a widget Qt made inside of another for its
    own use, which it tells by names as 'qt_scrollarea_viewport'. Written by
    hand on 2026-12-24 (the ledger's P274)."""
    from ..QtCore import QObject
    if QObject.parent(part) is not whole:
      return False
    return str(QObject.objectName(part)).startswith('qt_')

  def _settleHanded(
      self,
      ritualName: str,
      args: Tuple[Any, ...],
      taken: List[Any],
  ) -> None:
    """
    Qt has run a ritual on the C++ object. Tells each QObject the call
    handed over what it is kept for from here on:

    - Qt has given it a parent: it is kept until Qt removes it.
    - It is this one, or a parent of it, as the window of
      'field.installEventFilter(window)', or was only read: nothing.
    - This one goes on using it, as a view its model: it is kept until
      Qt removes this one, or until 'removeEventFilter' and its like
      are handed it. One that 'setModel' and its like put in its place
      ends its use as well.
    - Nobody can tell, or this one is no QObject, whose end Qt tells, as
      a QDBusConnection: it is kept until Qt removes it.

    Parameters
    ----------

    ritualName : str
      The ritual that ran.

    args : Tuple[Any, ...]
      What it was handed after the address of this one.

    taken : List[Any]
      The Uglies of what was handed over; see 'takeHanded'.
    """
    if self.isGone():
      return
    user, uses = self.getAddress(), Ugly.__used_by__
    handling = Ugly._handlingOf(ritualName, len(args))
    if handling == 'set' and ritualName in uses.get(user, ()):
      uses[user].pop(ritualName)._endUse(user, ritualName)
    stays = False
    for ugly in taken:
      if ugly.isGone():
        continue
      address = ugly.getAddress()
      if handling == 'end':
        for key in list(uses.get(user, ())):
          if isinstance(key, tuple) and key[1] == address:
            uses[user].pop(key)._endUse(user, key)
      if ugly.hasParent():
        stays = True
        ugly._keepWhereHeld()
        continue
      watched = self.isWatched()
      if handling in ('read', 'end') or watched and ugly._outlives(user):
        ugly.keepFor()
      elif handling is not None and watched:
        if handling == 'set':
          Ugly.__replacing_rituals__.add(ritualName)
        self._noteUser(user)
        ugly.keepFor(
            user, ritualName if handling == 'set' else (ritualName, address))
      else:
        stays = True
    if stays:
      Ugly.releaseGone()

  def _hearInLayout(self, args: Tuple[Any, ...]) -> None:
    """
    Has this one, where it is a layout, let go of the widgets it was handed
    as they end: in a window Qt does so, and a layout that is in none yet is
    told by nobody. Written by hand on 2026-12-23 (the ledger's P243).

    Parameters
    ----------

    args : Tuple[Any, ...]
      What the ritual took after the address of this one.
    """
    from ..QtWidgets import QLayout, QWidget
    if not isinstance(self._liveSide(), QLayout):
      return
    for address in args:
      other = Ugly.__by_address__.get(address, None) if (
          type(address) is int) else None
      if other is not None and isinstance(other._liveSide(), QWidget):
        Rituals.callFrom(
            'QtWidgets', 'ritual_cute_layout_hears', self.getAddress(),
            address)

  def letGo(self) -> None:
    """
    The program let go of the cute side of a QObject Python made, which
    Qt did not hold when it was last asked: Python alone held it, so
    Qt's 'deleteLater' removes the C++ object, as PySide does. Nothing
    is removed while Python ends, when Qt has removed the object
    already, or when it has a parent after all, which removes it. Nor
    when the object holds nothing any more, after 'setEmptied': Qt's
    'deleteLater' and 'parent' are functions of the object, which would
    read through nothing.

    The object waits for its removal until the function running now has
    returned to Qt's loop, however long that takes: Qt goes on sending
    it events, the one that removes it the last. The cute side that
    would answer is gone, so each function of the program handed to C++
    is taken back first, and Qt's own run from here on; see 'noteTaken'.
    An object that has a parent after all keeps them: there the program
    let go of one that Qt goes on using, and is told so as Qt calls it.
    What is no QObject and goes with this one, as the items of a scene, runs
    Qt's own functions as well where its cute side is gone; see 'isGoingAt'
    and 'CuteMixin._isGoingWith'.

    The object may live in another thread, which removes it at this very
    moment, as after 'worker.done.connect(worker.deleteLater)': each ritual
    here looks for itself, and has it stay until it is done (by hand on
    2026-12-23, the ledger's P239).
    """
    if sys.is_finalizing() or self.isEmptied():
      return
    watcher = self.__watcher_address__
    if watcher is None:
      return
    taken = self.__taken_keys__ or dict()
    for key, (partName, takeRitual) in [*taken.items()]:
      address = self.__cpp_address__
      if type(address) is HalfAddress:
        address = HalfAddress.settle(
            partName, takeRitual, (address, key, None))[0]
      if not Rituals.callFrom(
          'QtCore', self.__take_back_ritual__, watcher,
          Rituals.findAddress(partName, takeRitual), address, key):
        return
      taken.pop(key, None)
    Rituals.callFrom('QtCore', self.__remove_ritual__, watcher)

  def _dropTaken(self) -> None:
    """Takes back from C++ each function of the program handed to it, so
    that Qt's own run from here on; see 'noteTaken'."""
    address = self.getAddress()
    taken = vars(self).pop('__taken_keys__', None) or dict()
    for key, (partName, takeRitual) in taken.items():
      Rituals.callFrom(partName, takeRitual, address, key, None)

  def dropOneTaken(self, asked: bytes) -> None:
    """
    Takes one function of the program back from C++, so that Qt's own runs
    from here on; nothing where none was handed over. 'CuteMixin' calls this
    where a program deletes what it had put on the object; see
    'PutOnObject'.

    Parameters
    ----------

    asked : bytes
      The function of Qt, as 'noteTaken' was told it.
    """
    found = (self.__taken_keys__ or dict()).pop(asked, None)
    if found is not None:
      partName, takeRitual = found
      Rituals.callFrom(partName, takeRitual, self.getAddress(), asked, None)

  @classmethod
  def endTaken(cls) -> None:
    """
    Python ends: takes back from C++ each function of the program that a
    QObject still there was handed. Qt removes the application after Python
    is gone, and still asks the filters installed on it then, so that
    'app.installEventFilter(Own())' ended the program in a crash. Set to
    run after 'CuteMixin._finishDeletes'. The nodes of the scene graph that
    are still there tell of their end no more either; see
    'SceneUgly.endTelling'.
    """
    from . import SceneUgly
    for ugly in list(cls.__by_address__.values()):
      if ugly.__taken_keys__ and ugly.isWatched() and not ugly.isEmptied():
        if not ugly.isGone():
          ugly._dropTaken()
    SceneUgly.endTelling()
    Ugly.__taken_ended__ = True
    Ugly.stopTelling()

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the C++ object this Ugly stands for.

    Parameters
    ----------

    ritualName : str
      The name of the ritual, as its ritual file has it:
      'ritual_ZNK7QObject6parentEv'.

    *args : Any
      What the ritual takes after the address of the object, which is
      put first for you. Another object is passed as its address, from
      'getAddress', or as 'None' for no object. Text is passed as a
      'str', or as 'None' for Qt's null QString, 'QString()'.

    Returns
    -------

    Any
      What the ritual returns. An address comes back as an 'int', or
      'None' when C++ answered with no object. Text comes back as a
      'str'.

    Raises
    ------

    MissingVariable
      'setPartName' or 'setAddress' has not been called on this Ugly: a
      ritual is run only as a part sees it; see 'Rituals.callFrom'.

    RuntimeError
      Qt has removed the C++ object, which is known after 'watch'. Or
      the C++ object holds nothing any more, after 'setEmptied': raised
      naming it and the reason, before any ritual runs.

    NotImplementedError
      No sigil file lists a ritual of that name, so cutienator ships
      none. Or the ritual cannot run on this machine: its part is not
      installed, its target file was not built, the Qt here has no
      function for it, or 'Rituals.summon' left it out; see
      'Rituals.callFrom'.

    LookupError
      Several parts list the ritual, and the part of this Ugly sees none
      of them.

    TypeException
      Something that is neither a 'str' nor None stands where the ritual
      takes text.

    OverflowError
      A whole number does not fit the place the ritual takes it in; see
      'Rituals.callFrom'.

    OSError
      The system refused to open the target file; see
      'Rituals.getOpened'.

    BaseException
      Whatever a Python function raised that Qt called while the ritual
      ran, as a 'paintEvent' a class of a program wrote; see
      'Rituals.keepException'.
    """
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    if HalfAddress.__in_use__:
      address = self.__cpp_address__
      if type(address) is HalfAddress and self._liveSide() is not None:
        side = address.sideAt(
            self.__part_name__, ritualName, 0, len(args) + 1)[0]
        if side.uglySide is not self:
          return side.uglySide.call(ritualName, *args)
      if HalfAddress in map(type, args):
        args = HalfAddress.settle(
            self.__part_name__, ritualName, (address, *args))[1:]
    taken = Ugly.takeHanded(*args) if Ugly.__handed_over__ else None
    loose = Ugly.takeLoose(*args) if Ugly.__handed_loose__ else None
    isPlacing = Ugly.__placing_rituals__.get(ritualName, None)
    if isPlacing is None:
      isPlacing = bool(Ugly.__placing_words__.search(ritualName))
      Ugly.__placing_rituals__[ritualName] = isPlacing
    if isPlacing:
      self._refuseCircle(args, taken or [], ritualName)
    try:
      address = self.getAddress()
    except RuntimeError:
      Ugly.giveBack([*(taken or ()), *(loose or ())])
      raise
    try:
      out = Rituals.callFrom(
          self.__part_name__, ritualName, address, *args)
    except BaseException as exception:
      if taken or loose:
        #  Else it ran, and a function of the program Qt called has raised.
        if Rituals.wasRefused(exception):
          Ugly.giveBack([*(taken or ()), *(loose or ())])
        elif isinstance(exception, Exception):
          self._settleCall(ritualName, args, isPlacing, taken, loose)
      raise
    self._settleCall(ritualName, args, isPlacing, taken, loose)
    return out

  def _settleCall(
      self,
      ritualName: str,
      args: Tuple[Any, ...],
      isPlacing: bool,
      taken: Optional[List[Any]],
      loose: Optional[List[Any]],
  ) -> None:
    """
    Qt has run a ritual on the C++ object: settles who holds what it was
    handed; see '_settleHanded', '_holdHanded' and '_hearInLayout'.

    Parameters
    ----------

    ritualName : str
      The ritual that ran.

    args : Tuple[Any, ...]
      What it was handed after the address of this one.

    isPlacing : bool
      Whether it puts one object into another.

    taken : Optional[List[Any]]
      The Uglies of the QObjects handed over; see 'takeHanded'.

    loose : Optional[List[Any]]
      Those of the objects that are none; see 'takeLoose'.
    """
    if isPlacing and self.__part_name__ == 'QtWidgets':
      self._hearInLayout(args)
    if taken or ritualName in Ugly.__replacing_rituals__:
      self._settleHanded(ritualName, args, taken or [])
    if loose:
      self._holdHanded(loose)


#  A ritual called as Python's collector calls back leaves an exception
#  kept, as one a finalizer calls; see 'Rituals.noteFinalizer'.
Rituals.noteFinalizer(Ugly._beforeCollect)
