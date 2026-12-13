"""
QIconEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qiconengine.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QIcon

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QRect, QSize
  from . import QPainter, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QPainter = WAIT['QPainter']
  QPixmap = WAIT['QPixmap']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIconEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconEngine: a plain Python object standing in front
  of one C++ QIconEngine.

  What exists
  -----------

  Every function of Qt's QIconEngine that has a ritual and that Python can
  call so far, 14 names in all: 'paint', 'actualSize', 'pixmap', 'addPixmap',
  'addFile', 'key', 'clone', 'read', 'write', 'availableSizes', 'iconName',
  'isNull', 'scaledPixmap', 'virtual_hook'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconEngine::~QIconEngine()': the destructor: Python never removes
    a C++ QIconEngine.

  What has no ritual
  ------------------

  1 of the 18 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QIconEngine is created at the first use, not by
    'QIconEngine(...)': Python never removes it, and what its destructor
    undoes would last for good. Qt reads what it was handed as that is at the
    first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIconEngine.
  - A class of a program built on QIconEngine writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QIconEngine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class IconEngineHook(CuteNum):
    """
    The enum 'QIconEngine::IconEngineHook' of Qt, with the 2 names Qt gives
    in it.
    """

    IsNullHook = Kee[int](3)
    ScaledPixmapHook = Kee[int](4)

  #  The classes Qt writes inside QIconEngine, each a class in here as in
  #  C++.

  class ScaledPixmapArgument(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QIconEngine::ScaledPixmapArgument: a plain Python
    object standing in front of one C++ QIconEngine::ScaledPixmapArgument.

    C++ hands a QIconEngine::ScaledPixmapArgument around as a copy, so every
    C++ QIconEngine::ScaledPixmapArgument behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QIconEngine::ScaledPixmapArgument yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QIconEngine::ScaledPixmapArgument that Python can read are attributes, 5
    in all: 'size', 'mode', 'state', 'scale', 'pixmap'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QIconEngine::ScaledPixmapArgument::~ScaledPixmapArgument()': the
      destructor: Python removes its C++ QIconEngine::ScaledPixmapArgument by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QIconEngine::ScaledPixmapArgument is created by
      'QIconEngine::ScaledPixmapArgument(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QIconEngine::ScaledPixmapArgument back gives a copy
      the ritual made for Python, in a new cute
      QIconEngine::ScaledPixmapArgument.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QIconEngine::ScaledPixmapArgument'

    #  Qt's '~QIconEngine::ScaledPixmapArgument()'. Naming it makes this a
    #  value class: Python owns every C++ QIconEngine::ScaledPixmapArgument
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QIconEngine20ScaledPixmapArgumentD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QIconEngine::ScaledPixmapArgument, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()
    mode = Field()
    state = Field()
    scale = Field()
    pixmap = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize QIconEngine::ScaledPixmapArgument::size'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QIconEngine::ScaledPixmapArgument. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSize QIconEngine::ScaledPixmapArgument::size
      address = self.uglySide.call(
          'ritual_get_11QIconEngine20ScaledPixmapArgument4size',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @mode.GET
    def _getMode(self) -> QIcon.Mode:
      """
      Reads Qt's data member 'QIcon::Mode
      QIconEngine::ScaledPixmapArgument::mode'.
      """
      #  reads the data member QIcon::Mode
      #      QIconEngine::ScaledPixmapArgument::mode
      return QIcon.Mode(self.uglySide.call(
          'ritual_get_11QIconEngine20ScaledPixmapArgument4mode',
      ))

    @state.GET
    def _getState(self) -> QIcon.State:
      """
      Reads Qt's data member 'QIcon::State
      QIconEngine::ScaledPixmapArgument::state'.
      """
      #  reads the data member QIcon::State
      #      QIconEngine::ScaledPixmapArgument::state
      return QIcon.State(self.uglySide.call(
          'ritual_get_11QIconEngine20ScaledPixmapArgument5state',
      ))

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'qreal
      QIconEngine::ScaledPixmapArgument::scale'.
      """
      #  reads the data member qreal QIconEngine::ScaledPixmapArgument::scale
      return self.uglySide.call(
          'ritual_get_11QIconEngine20ScaledPixmapArgument5scale',
      )

    @pixmap.GET
    def _getPixmap(self) -> QPixmap:
      """
      Reads Qt's data member 'QPixmap
      QIconEngine::ScaledPixmapArgument::pixmap' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QIconEngine::ScaledPixmapArgument. It keeps this object alive while it
      is held.
      """
      #  reads the data member QPixmap
      #      QIconEngine::ScaledPixmapArgument::pixmap
      address = self.uglySide.call(
          'ritual_get_11QIconEngine20ScaledPixmapArgument6pixmap',
      )
      from . import QPixmap
      return QPixmap._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QIconEngine::ScaledPixmapArgument::size'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize QIconEngine::ScaledPixmapArgument::size
      self.uglySide.call(
          'ritual_set_11QIconEngine20ScaledPixmapArgument4size',
          self._valueOf(value),
      )

    @mode.SET
    def _setMode(self, value: QIcon.Mode) -> None:
      """
      Writes Qt's data member 'QIcon::Mode
      QIconEngine::ScaledPixmapArgument::mode'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QIcon.Mode):
        raise TypeException('mode', value, QIcon.Mode)
      #  writes the data member QIcon::Mode
      #      QIconEngine::ScaledPixmapArgument::mode
      self.uglySide.call(
          'ritual_set_11QIconEngine20ScaledPixmapArgument4mode', value.value,
      )

    @state.SET
    def _setState(self, value: QIcon.State) -> None:
      """
      Writes Qt's data member 'QIcon::State
      QIconEngine::ScaledPixmapArgument::state'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QIcon.State):
        raise TypeException('state', value, QIcon.State)
      #  writes the data member QIcon::State
      #      QIconEngine::ScaledPixmapArgument::state
      self.uglySide.call(
          'ritual_set_11QIconEngine20ScaledPixmapArgument5state',
          value.value,
      )

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QIconEngine::ScaledPixmapArgument::scale'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member qreal
      #      QIconEngine::ScaledPixmapArgument::scale
      self.uglySide.call(
          'ritual_set_11QIconEngine20ScaledPixmapArgument5scale', value,
      )

    @pixmap.SET
    def _setPixmap(self, value: QPixmap) -> None:
      """
      Writes Qt's data member 'QPixmap
      QIconEngine::ScaledPixmapArgument::pixmap'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QPixmap
      if not isinstance(value, QPixmap):
        raise TypeException('pixmap', value, QPixmap)
      #  writes the data member QPixmap
      #      QIconEngine::ScaledPixmapArgument::pixmap
      self.uglySide.call(
          'ritual_set_11QIconEngine20ScaledPixmapArgument6pixmap',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScaledPixmapArgument:
      """
      Gives a new QIconEngine::ScaledPixmapArgument made by Qt's copy
      constructor: a C++ QIconEngine::ScaledPixmapArgument of its own, which
      Python owns, holding what this one holds.
      """
      return QIconEngine.ScaledPixmapArgument(self)

    def __deepcopy__(self, memo: dict) -> ScaledPixmapArgument:
      """As '__copy__': C++ copies a QIconEngine::ScaledPixmapArgument whole."""
      return QIconEngine.ScaledPixmapArgument(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qiconengine-scaledpixmapargument.html
      """
      #  QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument()
      self._noteCreation(
          QIconEngine.ScaledPixmapArgument, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QIconEngine20ScaledPixmapArgumentC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QIconEngine.ScaledPixmapArgument) -> None:
      """
      Calls Qt's
      'QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument(const
      QIconEngine::ScaledPixmapArgument &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qiconengine-scaledpixmapargument.html

      Parameters
      ----------

      other : QIconEngine.ScaledPixmapArgument
        Passed on as a value: Qt reads the C++
        QIconEngine::ScaledPixmapArgument, which stays Python's own.
      """
      #  QIconEngine::ScaledPixmapArgument::ScaledPixmapArgument(const
      #      QIconEngine::ScaledPixmapArgument &other)
      self._noteCreation(
          QIconEngine.ScaledPixmapArgument, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN11QIconEngine20ScaledPixmapArgumentC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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
  __qt_class__ = 'QIconEngine'

  #  A C++ QIconEngine Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIconEngine'

  #  The functions Qt calls itself that QIconEngine is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'paint': (
          ('_ZN11QIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5Stat'
           'eE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtCore:QRect'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'actualSize': (
          ('_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE',
           ('address', 'value', 'QtCore:QSize'),
           (
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'pixmap': (
          ('_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'addPixmap': (
          ('_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5StateE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QPixmap'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'addFile': (
          ('_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_5St'
           'ateE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'key': (
          ('_ZNK11QIconEngine3keyEv',
           ('address', 'text', ''),
           ()),
      ),
      'clone': (
          ('_ZNK11QIconEngine5cloneEv',
           ('address', 'address', 'QtGui:QIconEngine'),
           ()),
      ),
      'read': (
          ('_ZN11QIconEngine4readER11QDataStream',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
      'write': (
          ('_ZNK11QIconEngine5writeER11QDataStream',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QDataStream'),
           )),
      ),
      'availableSizes': (
          ('_ZN11QIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE',
           ('address', 'list', 'QList|QtCore:QSize'),
           (
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
           )),
      ),
      'iconName': (
          ('_ZN11QIconEngine8iconNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'isNull': (
          ('_ZN11QIconEngine6isNullEv',
           ('bool', 'number', ''),
           ()),
      ),
      'scaledPixmap': (
          ('_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateE'
           'd',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtCore:QSize'),
               ('int', 'enum', 'QtGui:QIcon.Mode'),
               ('int', 'enum', 'QtGui:QIcon.State'),
               ('double', 'number', ''),
           )),
      ),
      'virtual_hook': (
          ('_ZN11QIconEngine12virtual_hookEiPv',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def key(self) -> str:
    """
    Calls Qt's 'QString QIconEngine::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIconEngine::key() const
    ritual = 'ritual_ZNK11QIconEngine3keyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIconEngine3keyEv'
    return self.uglySide.call(ritual)

  @AbstractCute
  def clone(self) -> Optional[QIconEngine]:
    """
    Qt's 'QIconEngine *QIconEngine::clone() const', an abstract method: a
    class built on QIconEngine writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#clone

    Returns
    -------

    Optional[QIconEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QIconEngine, as
      'super().clone()': Qt has no 'clone' of its own to run.
    """
    #  QIconEngine *QIconEngine::clone() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QIconEngine has no 'clone' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK11QIconEngine5cloneEv')
    return QIconEngine._cuteAt(address)

  @overload(QDataStream)
  def write(self, out: QDataStream) -> bool:
    """
    Calls Qt's 'bool QIconEngine::write(QDataStream &out) const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#write

    Parameters
    ----------

    out : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QIconEngine::write(QDataStream &out) const
    ritual = 'ritual_ZNK11QIconEngine5writeER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QIconEngine5writeER11QDataStream'
    return self.uglySide.call(ritual, self._addressOf(out))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's 'QIconEngine::QIconEngine()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#QIconEngine
    """
    #  QIconEngine::QIconEngine()
    self._noteCreation(QIconEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QIconEngineC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIconEngine) -> None:
    """
    Notes what was given, for Qt's 'QIconEngine::QIconEngine(const
    QIconEngine &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#QIconEngine

    Parameters
    ----------

    other : QIconEngine
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QIconEngine::QIconEngine(const QIconEngine &other)
    self._noteCreation(QIconEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QIconEngineC1ERKS_', self._addressOf(other),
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

  @overload(QPainter, QRect, QIcon.Mode, QIcon.State)
  @overload(NoneType, QRect, QIcon.Mode, QIcon.State)
  @AbstractCute
  def paint(
      self,
      painter: Optional[QPainter],
      rect: QRect,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> None:
    """
    Qt's 'void QIconEngine::paint(QPainter *painter, const QRect &rect,
    QIcon::Mode mode, QIcon::State state)', an abstract method: a class built
    on QIconEngine writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QIconEngine, as
      'super().paint(painter, rect, mode, state)': Qt has no 'paint' of its
      own to run.
    """
    #  void QIconEngine::paint(QPainter *painter, const QRect &rect,
    #      QIcon::Mode mode, QIcon::State state)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QIconEngine has no 'paint' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN11QIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5S'
        'tateE',
        self._addressOf(painter), self._valueOf(rect), mode.value,
        state.value,
    )

  @overload(QSize, QIcon.Mode, QIcon.State)
  def actualSize(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> QSize:
    """
    Calls Qt's 'QSize QIconEngine::actualSize(const QSize &size, QIcon::Mode
    mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#actualSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state)
    ritual = (
        'ritual_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5State'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_'
          '5StateE')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QSize, QIcon.Mode, QIcon.State)
  def pixmap(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QIconEngine::pixmap(const QSize &size, QIcon::Mode
    mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#pixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state)
    ritual = 'ritual_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5Stat'
          'eE')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QPixmap, QIcon.Mode, QIcon.State)
  def addPixmap(
      self,
      pixmap: QPixmap,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> None:
    """
    Calls Qt's 'void QIconEngine::addPixmap(const QPixmap &pixmap,
    QIcon::Mode mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#addPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.
    """
    #  void QIconEngine::addPixmap(const QPixmap &pixmap, QIcon::Mode mode,
    #      QIcon::State state)
    ritual = (
        'ritual_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5State'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_'
          '5StateE')
    self.uglySide.call(
        ritual, self._valueOf(pixmap), mode.value, state.value,
    )

  @overload(str, QSize, QIcon.Mode, QIcon.State)
  def addFile(
      self,
      fileName: str,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> None:
    """
    Calls Qt's 'void QIconEngine::addFile(const QString &fileName, const
    QSize &size, QIcon::Mode mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#addFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.
    """
    #  void QIconEngine::addFile(const QString &fileName, const QSize &size,
    #      QIcon::Mode mode, QIcon::State state)
    ritual = (
        'ritual_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_'
        '5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4Mod'
          'eENS6_5StateE')
    self.uglySide.call(
        ritual, fileName, self._valueOf(size), mode.value, state.value,
    )

  @overload(QDataStream)
  def read(self, in_: QDataStream) -> bool:
    """
    Calls Qt's 'bool QIconEngine::read(QDataStream &in)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#read

    Parameters
    ----------

    in_ : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QIconEngine::read(QDataStream &in)
    ritual = 'ritual_ZN11QIconEngine4readER11QDataStream'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QIconEngine4readER11QDataStream'
    return self.uglySide.call(ritual, self._addressOf(in_))

  @overload()
  @overload(QIcon.Mode)
  @overload(QIcon.Mode, QIcon.State)
  def availableSizes(
      self,
      mode: QIcon.Mode = QIcon.Mode.Normal,
      state: QIcon.State = QIcon.State.Off,
  ) -> QList[QSize]:
    """
    Calls Qt's 'QList<QSize> QIconEngine::availableSizes(QIcon::Mode mode,
    QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#availableSizes

    Parameters
    ----------

    mode : QIcon.Mode
      Passed on as its number. May be left out, as in Qt: it is then
      QIcon.Mode.Normal.

    state : QIcon.State
      Passed on as its number. May be left out, as in Qt: it is then
      QIcon.State.Off.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSize> QIconEngine::availableSizes(QIcon::Mode mode,
    #      QIcon::State state)
    ritual = (
        'ritual_ZN11QIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine14availableSizesEN5QIcon4ModeENS0_5Sta'
          'teE')
    address = self.uglySide.call(ritual, mode.value, state.value)
    from ..QtCore import QSize
    return QList[QSize]._cuteOwning(address)

  def iconName(self) -> str:
    """
    Calls Qt's 'QString QIconEngine::iconName()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#iconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIconEngine::iconName()
    ritual = 'ritual_ZN11QIconEngine8iconNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QIconEngine8iconNameEv'
    return self.uglySide.call(ritual)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QIconEngine::isNull()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#isNull
    """
    #  bool QIconEngine::isNull()
    ritual = 'ritual_ZN11QIconEngine6isNullEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QIconEngine6isNullEv'
    return self.uglySide.call(ritual)

  @overload(QSize, QIcon.Mode, QIcon.State, float)
  def scaledPixmap(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
      scale: float,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QIconEngine::scaledPixmap(const QSize &size,
    QIcon::Mode mode, QIcon::State state, qreal scale)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#scaledPixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    scale : float
      Passed on as it is.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QIconEngine::scaledPixmap(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state, qreal scale)
    ritual = (
        'ritual_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5Sta'
        'teEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS'
          '3_5StateEd')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value, scale,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(int, object)
  def virtual_hook(self, id: int, data: object) -> None:
    """
    Calls Qt's 'void QIconEngine::virtual_hook(int id, void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconengine.html#virtual_hook

    Parameters
    ----------

    id : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QIconEngine::virtual_hook(int id, void *data)
    data = self._memoryOf(data, None, True)
    ritual = 'ritual_ZN11QIconEngine12virtual_hookEiPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QIconEngine12virtual_hookEiPv'
    self.uglySide.call(ritual, id, data[0])
