"""
QLottieRepeater binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLottie/6.12.0/QtLottie/private/qlottierepeater_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QLottieRepeater to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from . import QLottieBase, QLottieShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QLottieRenderer, QLottieRepeaterTransform
  from ..QtCore import QJsonObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonObject = WAIT['QJsonObject']
  QLottieRenderer = WAIT['QLottieRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLottieRepeater(QLottieShape):
  """
  The cute side of Qt's QLottieRepeater: a plain Python object standing in
  front of one C++ QLottieRepeater.

  It is built on the cute 'QLottieShape', as Qt's QLottieRepeater is built on
  Qt's QLottieShape, and has everything that class has.

  C++ hands a QLottieRepeater around as a copy, so every C++ QLottieRepeater
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLottieRepeater that has a ritual and that Python
  can call so far, 7 names in all: 'clone', 'construct', 'updateProperties',
  'render', 'copies', 'offset', 'transform'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QLottieRepeater that Python
  can read are attributes, 1 in all: 'm_transform'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLottieRepeater::~QLottieRepeater()': the destructor: Python
    removes its C++ QLottieRepeater by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QLottieRepeater is created at the first use, not by
    'QLottieRepeater(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLottieRepeater back gives a copy the ritual made for
    Python, in a new cute QLottieRepeater.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLottieRepeater'

  #  What C++ makes a QLottieRepeater of, unasked, where a QLottieRepeater is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QLottieRepeater is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QJsonObject',)

  #  A C++ QLottieRepeater Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLottieRepeater'

  #  Qt's '~QLottieRepeater()'. Naming it makes this a value class: Python
  #  owns every C++ QLottieRepeater behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QLottieRepeaterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLottieRepeater, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transform.GET
  def _getM_transform(self) -> QLottieRepeaterTransform:
    """
    Reads Qt's data member 'QLottieRepeaterTransform
    QLottieRepeater::m_transform' in place: what it gives stands for the
    member itself, and a change made through it changes this QLottieRepeater.
    It keeps this object alive while it is held.
    """
    #  reads the data member QLottieRepeaterTransform
    #      QLottieRepeater::m_transform
    address = self.uglySide.call('ritual_get_15QLottieRepeater11m_transform')
    from . import QLottieRepeaterTransform
    return QLottieRepeaterTransform._cuteInside(address, self)

  def clone(self) -> Optional[QLottieBase]:
    """
    Calls Qt's 'QLottieBase *QLottieRepeater::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#clone

    Returns
    -------

    Optional[QLottieBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLottieBase *QLottieRepeater::clone() const
    ritual = 'ritual_ZNK15QLottieRepeater5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QLottieRepeater5cloneEv'
    address = self.uglySide.call(ritual)
    return QLottieBase._cuteAt(address)

  def copies(self) -> int:
    """
    Calls Qt's 'int QLottieRepeater::copies() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#copies
    """
    #  int QLottieRepeater::copies() const
    return self.uglySide.call('ritual_ZNK15QLottieRepeater6copiesEv')

  def offset(self) -> float:
    """
    Calls Qt's 'qreal QLottieRepeater::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#offset
    """
    #  qreal QLottieRepeater::offset() const
    return self.uglySide.call('ritual_ZNK15QLottieRepeater6offsetEv')

  def transform(self) -> QLottieRepeaterTransform:
    """
    Calls Qt's 'const QLottieRepeaterTransform &QLottieRepeater::transform()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#transform

    Returns
    -------

    QLottieRepeaterTransform
      A new cute QLottieRepeaterTransform around the copy Qt gave back.
      Python owns it.
    """
    #  const QLottieRepeaterTransform &QLottieRepeater::transform() const
    address = self.uglySide.call('ritual_ZNK15QLottieRepeater9transformEv')
    from . import QLottieRepeaterTransform
    return QLottieRepeaterTransform._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLottieRepeater:
    """
    Gives a new QLottieRepeater made by Qt's copy constructor: a C++
    QLottieRepeater of its own, which Python owns, holding what this one
    holds.
    """
    return QLottieRepeater(self)

  def __deepcopy__(self, memo: dict) -> QLottieRepeater:
    """As '__copy__': C++ copies a QLottieRepeater whole."""
    return QLottieRepeater(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLottieRepeater::QLottieRepeater()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottierepeater.html#QLottieRepeater
    """
    #  QLottieRepeater::QLottieRepeater()
    self._noteCreation(QLottieRepeater, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN15QLottieRepeaterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLottieRepeater) -> None:
    """
    Notes what was given, for Qt's 'QLottieRepeater::QLottieRepeater(const
    QLottieRepeater &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottierepeater.html#QLottieRepeater

    Parameters
    ----------

    other : QLottieRepeater
      Passed on as a value: Qt reads the C++ QLottieRepeater, which stays
      Python's own.
    """
    #  QLottieRepeater::QLottieRepeater(const QLottieRepeater &other)
    self._noteCreation(QLottieRepeater, lambda: Rituals.callFrom(
        'QtLottie', 'ritual_ZN15QLottieRepeaterC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QJsonObject)
  @overload(QJsonObject, QLottieBase)
  @overload(QJsonObject, NoneType)
  def __init__(
      self,
      definition: QJsonObject,
      parent: Optional[QLottieBase] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QLottieRepeater::QLottieRepeater(const
    QJsonObject &definition, QLottieBase *parent)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottierepeater.html#QLottieRepeater

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    parent : Optional[QLottieBase]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QLottieRepeater::QLottieRepeater(const QJsonObject &definition,
    #      QLottieBase *parent)
    self._noteCreation(QLottieRepeater, lambda: Rituals.callFrom(
        'QtLottie',
        'ritual_ZN15QLottieRepeaterC1ERK11QJsonObjectP11QLottieBase',
        self._valueOf(definition), self._addressOf(parent),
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

  @overload(QJsonObject)
  def construct(self, definition: QJsonObject) -> None:
    """
    Calls Qt's 'void QLottieRepeater::construct(const QJsonObject
    &definition)'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#construct

    Parameters
    ----------

    definition : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void QLottieRepeater::construct(const QJsonObject &definition)
    self.uglySide.call(
        'ritual_ZN15QLottieRepeater9constructERK11QJsonObject',
        self._valueOf(definition),
    )

  @overload(int)
  def updateProperties(self, frame: int) -> None:
    """
    Calls Qt's 'void QLottieRepeater::updateProperties(int frame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlottierepeater.html#updateProperties

    Parameters
    ----------

    frame : int
      Passed on as it is.
    """
    #  void QLottieRepeater::updateProperties(int frame)
    ritual = 'ritual_ZN15QLottieRepeater16updatePropertiesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QLottieRepeater16updatePropertiesEi'
    self.uglySide.call(ritual, frame)

  @overload(QLottieRenderer)
  def render(self, renderer: QLottieRenderer) -> None:
    """
    Calls Qt's 'void QLottieRepeater::render(QLottieRenderer &renderer)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlottierepeater.html#render

    Parameters
    ----------

    renderer : QLottieRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLottieRepeater::render(QLottieRenderer &renderer) const
    ritual = 'ritual_ZNK15QLottieRepeater6renderER15QLottieRenderer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QLottieRepeater6renderER15QLottieRenderer'
    self.uglySide.call(ritual, self._addressOf(renderer))
