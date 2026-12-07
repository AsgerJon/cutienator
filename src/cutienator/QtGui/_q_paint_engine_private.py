"""
QPaintEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPaintEnginePrivate to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QPaintEngine, QRegion, QTextItemInt, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintEngine = WAIT['QPaintEngine']
  QPointF = WAIT['QPointF']
  QRegion = WAIT['QRegion']
  QTextItemInt = WAIT['QTextItemInt']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPaintEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPaintEnginePrivate: a plain Python object standing
  in front of one C++ QPaintEnginePrivate.

  C++ hands a QPaintEnginePrivate around as a copy, so every C++
  QPaintEnginePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPaintEnginePrivate that has a ritual and that
  Python can call so far, 10 names in all: 'q_func', 'updateSystemClip',
  'setSystemTransform', 'setSystemViewport', 'setSystemTransformAndViewport',
  'systemStateChanged', 'drawBoxTextItem', 'get', 'aggregateEngine',
  'nativeHandle'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QPaintEnginePrivate that Python can read are
  attributes, 10 in all: 'pdev', 'q_ptr', 'baseSystemClip', 'systemClip',
  'systemRect', 'systemViewport', 'systemTransform', 'currentClipDevice',
  'hasSystemTransform', 'hasSystemViewport'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPaintEngine *QPaintEnginePrivate::q_func() const': takes in
    Python what 'QPaintEngine *QPaintEnginePrivate::q_func()' takes.
  - Qt's 'QPaintEnginePrivate::~QPaintEnginePrivate()': the destructor:
    Python removes its C++ QPaintEnginePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPaintEnginePrivate is created at the first use, not by
    'QPaintEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPaintEnginePrivate back gives a copy the ritual made
    for Python, in a new cute QPaintEnginePrivate.
  - A class of a program built on QPaintEnginePrivate writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPaintEngine)
  @overload(NoneType)
  def get(
      paintEngine: Optional[QPaintEngine],
  ) -> Optional[QPaintEnginePrivate]:
    """
    Calls Qt's 'QPaintEnginePrivate *QPaintEnginePrivate::get(QPaintEngine
    *paintEngine)'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengineprivate.html#get

    Parameters
    ----------

    paintEngine : Optional[QPaintEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPaintEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintEnginePrivate *QPaintEnginePrivate::get(QPaintEngine
    #      *paintEngine)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPaintEnginePrivate3getEP12QPaintEngine',
        CuteMixin._addressOf(paintEngine),
    )
    return QPaintEnginePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPaintEnginePrivate'

  #  A C++ QPaintEnginePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPaintEnginePrivate'

  #  The functions Qt calls itself that QPaintEnginePrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'systemStateChanged': (
          ('_ZN19QPaintEnginePrivate18systemStateChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'aggregateEngine': (
          ('_ZN19QPaintEnginePrivate15aggregateEngineEv',
           ('address', 'address', 'QtGui:QPaintEngine'),
           ()),
      ),
      'nativeHandle': (
          ('_ZN19QPaintEnginePrivate12nativeHandleEv',
           ('address', 'memory', ''),
           ()),
      ),
  }

  #  Qt's '~QPaintEnginePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPaintEnginePrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QPaintEnginePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPaintEnginePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  pdev = Field()
  q_ptr = Field()
  baseSystemClip = Field()
  systemClip = Field()
  systemRect = Field()
  systemViewport = Field()
  systemTransform = Field()
  currentClipDevice = Field()
  hasSystemTransform = Field()
  hasSystemViewport = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pdev.GET
  def _getPdev(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice * QPaintEnginePrivate::pdev'.
    """
    #  reads the data member QPaintDevice * QPaintEnginePrivate::pdev
    address = self.uglySide.call('ritual_get_19QPaintEnginePrivate4pdev')
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine * QPaintEnginePrivate::q_ptr'.
    """
    #  reads the data member QPaintEngine * QPaintEnginePrivate::q_ptr
    address = self.uglySide.call('ritual_get_19QPaintEnginePrivate5q_ptr')
    from . import QPaintEngine
    return QPaintEngine._cuteAt(address)

  @baseSystemClip.GET
  def _getBaseSystemClip(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPaintEnginePrivate::baseSystemClip' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPaintEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QPaintEnginePrivate::baseSystemClip
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate14baseSystemClip',
    )
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @systemClip.GET
  def _getSystemClip(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPaintEnginePrivate::systemClip' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPaintEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QPaintEnginePrivate::systemClip
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate10systemClip',
    )
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @systemRect.GET
  def _getSystemRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPaintEnginePrivate::systemRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPaintEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QPaintEnginePrivate::systemRect
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate10systemRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @systemViewport.GET
  def _getSystemViewport(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QPaintEnginePrivate::systemViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPaintEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QPaintEnginePrivate::systemViewport
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate14systemViewport',
    )
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @systemTransform.GET
  def _getSystemTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QPaintEnginePrivate::systemTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPaintEnginePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QPaintEnginePrivate::systemTransform
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate15systemTransform',
    )
    from . import QTransform
    return QTransform._cuteInside(address, self)

  @currentClipDevice.GET
  def _getCurrentClipDevice(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice *
    QPaintEnginePrivate::currentClipDevice'.
    """
    #  reads the data member QPaintDevice *
    #      QPaintEnginePrivate::currentClipDevice
    address = self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate17currentClipDevice',
    )
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @hasSystemTransform.GET
  def _getHasSystemTransform(self) -> int:
    """
    Reads Qt's data member 'uint QPaintEnginePrivate::hasSystemTransform'.
    """
    #  reads the data member uint QPaintEnginePrivate::hasSystemTransform
    return self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate18hasSystemTransform',
    )

  @hasSystemViewport.GET
  def _getHasSystemViewport(self) -> int:
    """
    Reads Qt's data member 'uint QPaintEnginePrivate::hasSystemViewport'.
    """
    #  reads the data member uint QPaintEnginePrivate::hasSystemViewport
    return self.uglySide.call(
        'ritual_get_19QPaintEnginePrivate17hasSystemViewport',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pdev.SET
  def _setPdev(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice * QPaintEnginePrivate::pdev'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('pdev', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice * QPaintEnginePrivate::pdev
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate4pdev',
        self._addressOf(value, 'QPaintDevice'),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine * QPaintEnginePrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPaintEngine
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('q_ptr', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine * QPaintEnginePrivate::q_ptr
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate5q_ptr', self._addressOf(value),
    )

  @baseSystemClip.SET
  def _setBaseSystemClip(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPaintEnginePrivate::baseSystemClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('baseSystemClip', value, QRegion)
    #  writes the data member QRegion QPaintEnginePrivate::baseSystemClip
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate14baseSystemClip',
        self._valueOf(value),
    )

  @systemClip.SET
  def _setSystemClip(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPaintEnginePrivate::systemClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('systemClip', value, QRegion)
    #  writes the data member QRegion QPaintEnginePrivate::systemClip
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate10systemClip', self._valueOf(value),
    )

  @systemRect.SET
  def _setSystemRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPaintEnginePrivate::systemRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('systemRect', value, QRect)
    #  writes the data member QRect QPaintEnginePrivate::systemRect
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate10systemRect', self._valueOf(value),
    )

  @systemViewport.SET
  def _setSystemViewport(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QPaintEnginePrivate::systemViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('systemViewport', value, QRegion)
    #  writes the data member QRegion QPaintEnginePrivate::systemViewport
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate14systemViewport',
        self._valueOf(value),
    )

  @systemTransform.SET
  def _setSystemTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QPaintEnginePrivate::systemTransform'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('systemTransform', value, QTransform)
    #  writes the data member QTransform QPaintEnginePrivate::systemTransform
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate15systemTransform',
        self._valueOf(value),
    )

  @currentClipDevice.SET
  def _setCurrentClipDevice(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice *
    QPaintEnginePrivate::currentClipDevice'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('currentClipDevice', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice *
    #      QPaintEnginePrivate::currentClipDevice
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate17currentClipDevice',
        self._addressOf(value, 'QPaintDevice'),
    )

  @hasSystemTransform.SET
  def _setHasSystemTransform(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPaintEnginePrivate::hasSystemTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasSystemTransform', value, int)
    #  writes the data member uint QPaintEnginePrivate::hasSystemTransform
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate18hasSystemTransform', value,
    )

  @hasSystemViewport.SET
  def _setHasSystemViewport(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPaintEnginePrivate::hasSystemViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasSystemViewport', value, int)
    #  writes the data member uint QPaintEnginePrivate::hasSystemViewport
    self.uglySide.call(
        'ritual_set_19QPaintEnginePrivate17hasSystemViewport', value,
    )

  @overload(QTransform)
  def setSystemTransform(self, xform: QTransform) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::setSystemTransform(const QTransform
    &xform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#setSystemTransform

    Parameters
    ----------

    xform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QPaintEnginePrivate::setSystemTransform(const QTransform &xform)
    self.uglySide.call(
        'ritual_ZN19QPaintEnginePrivate18setSystemTransformERK10QTransform',
        self._valueOf(xform),
    )

  @overload(QRegion)
  def setSystemViewport(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::setSystemViewport(const QRegion
    &region)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#setSystemViewport

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QPaintEnginePrivate::setSystemViewport(const QRegion &region)
    self.uglySide.call(
        'ritual_ZN19QPaintEnginePrivate17setSystemViewportERK7QRegion',
        self._valueOf(region),
    )

  @overload(QTransform, QRegion)
  def setSystemTransformAndViewport(
      self,
      xform: QTransform,
      region: QRegion,
  ) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::setSystemTransformAndViewport(const
    QTransform &xform, const QRegion &region)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html

    Parameters
    ----------

    xform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QPaintEnginePrivate::setSystemTransformAndViewport(const
    #      QTransform &xform, const QRegion &region)
    self.uglySide.call(
        'ritual_ZN19QPaintEnginePrivate29setSystemTransformAndViewportERK10'
        'QTransformRK7QRegion',
        self._valueOf(xform), self._valueOf(region),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPaintEnginePrivate:
    """
    Gives a new QPaintEnginePrivate made by Qt's copy constructor: a C++
    QPaintEnginePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPaintEnginePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPaintEnginePrivate:
    """As '__copy__': C++ copies a QPaintEnginePrivate whole."""
    return QPaintEnginePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPaintEnginePrivate::QPaintEnginePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#QPaintEnginePrivate
    """
    #  QPaintEnginePrivate::QPaintEnginePrivate()
    self._noteCreation(QPaintEnginePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPaintEnginePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPaintEnginePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPaintEnginePrivate::QPaintEnginePrivate(const QPaintEnginePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#QPaintEnginePrivate

    Parameters
    ----------

    other : QPaintEnginePrivate
      Passed on as a value: Qt reads the C++ QPaintEnginePrivate, which stays
      Python's own.
    """
    #  QPaintEnginePrivate::QPaintEnginePrivate(const QPaintEnginePrivate
    #      &other)
    self._noteCreation(QPaintEnginePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPaintEnginePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QPaintEngine]:
    """
    Calls Qt's 'QPaintEngine *QPaintEnginePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengineprivate.html#q_func

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintEngine *QPaintEnginePrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QPaintEnginePrivate6q_funcEv')
    from . import QPaintEngine
    return QPaintEngine._cuteAt(address)

  def updateSystemClip(self) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::updateSystemClip()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#updateSystemClip
    """
    #  void QPaintEnginePrivate::updateSystemClip()
    self.uglySide.call('ritual_ZN19QPaintEnginePrivate16updateSystemClipEv')

  def systemStateChanged(self) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::systemStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#systemStateChanged
    """
    #  void QPaintEnginePrivate::systemStateChanged()
    ritual = 'ritual_ZN19QPaintEnginePrivate18systemStateChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QPaintEnginePrivate18systemStateChangedEv'
    self.uglySide.call(ritual)

  @overload(QPointF, QTextItemInt)
  def drawBoxTextItem(self, p: QPointF, ti: QTextItemInt) -> None:
    """
    Calls Qt's 'void QPaintEnginePrivate::drawBoxTextItem(const QPointF &p,
    const QTextItemInt &ti)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#drawBoxTextItem

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    ti : QTextItemInt
      Passed on as a value: Qt reads the C++ QTextItemInt, which stays
      Python's own.
    """
    #  void QPaintEnginePrivate::drawBoxTextItem(const QPointF &p, const
    #      QTextItemInt &ti)
    self.uglySide.call(
        'ritual_ZN19QPaintEnginePrivate15drawBoxTextItemERK7QPointFRK12QTex'
        'tItemInt',
        self._valueOf(p, 'QPointF'), self._valueOf(ti),
    )

  def aggregateEngine(self) -> Optional[QPaintEngine]:
    """
    Calls Qt's 'QPaintEngine *QPaintEnginePrivate::aggregateEngine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#aggregateEngine

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
    ritual = 'ritual_ZN19QPaintEnginePrivate15aggregateEngineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QPaintEnginePrivate15aggregateEngineEv'
    address = self.uglySide.call(ritual)
    from . import QPaintEngine
    return QPaintEngine._cuteAt(address)

  def nativeHandle(self) -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QPaintEnginePrivate::nativeHandle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineprivate.html#nativeHandle

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
    ritual = 'ritual_ZN19QPaintEnginePrivate12nativeHandleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QPaintEnginePrivate12nativeHandleEv'
    return self.uglySide.call(ritual)
