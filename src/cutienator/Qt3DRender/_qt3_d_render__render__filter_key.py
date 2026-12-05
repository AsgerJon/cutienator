"""
Qt3DRender::Render::FilterKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/filterkey_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::FilterKey to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FilterKey(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::FilterKey: a plain Python object
  standing in front of one C++ Qt3DRender::Render::FilterKey.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::FilterKey is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FilterKey that has a ritual and
  that Python can call so far, 5 names in all: 'cleanup', 'value', 'name',
  'syncFromFrontEnd', 'equals'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::Render::FilterKey that
  Python can read are attributes, 2 in all: 'm_value', 'm_name'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::FilterKey::~FilterKey()': the destructor:
    Python never removes a C++ Qt3DRender::Render::FilterKey.
  - Qt's 'bool operator==(const FilterKey &lhs, const FilterKey &rhs)': an
    operator between other classes, written inside this one.
  - Qt's 'bool operator!=(const FilterKey &lhs, const FilterKey &rhs)': an
    operator between other classes, written inside this one.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FilterKey is created at the first use, not by
    'Qt3DRender::Render::FilterKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::FilterKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::FilterKey'

  #  A C++ Qt3DRender::Render::FilterKey Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_FilterKey'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::FilterKey, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_value = Field()
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.GET
  def _getM_value(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant Qt3DRender::Render::FilterKey::m_value'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::FilterKey. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant Qt3DRender::Render::FilterKey::m_value
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9FilterKey7m_value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::Render::FilterKey::m_name'.
    """
    #  reads the data member QString Qt3DRender::Render::FilterKey::m_name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9FilterKey6m_name',
    )

  def value(self) -> QVariant:
    """
    Calls Qt's 'const QVariant &Qt3DRender::Render::FilterKey::value()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#value

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  const QVariant &Qt3DRender::Render::FilterKey::value() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9FilterKey5valueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'const QString &Qt3DRender::Render::FilterKey::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &Qt3DRender::Render::FilterKey::name() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9FilterKey4nameEv',
    )

  @overload(THIS)
  def equals(self, other: FilterKey) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::FilterKey::equals(const FilterKey
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#equals

    Parameters
    ----------

    other : FilterKey
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::Render::FilterKey::equals(const FilterKey &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9FilterKey6equalsERKS1_',
        self._addressOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.SET
  def _setM_value(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::Render::FilterKey::m_value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_value', value, QVariant)
    #  writes the data member QVariant Qt3DRender::Render::FilterKey::m_value
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9FilterKey7m_value',
        self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::Render::FilterKey::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DRender::Render::FilterKey::m_name
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9FilterKey6m_name', value,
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
    'Qt3DRender::Render::FilterKey::FilterKey()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#FilterKey
    """
    #  Qt3DRender::Render::FilterKey::FilterKey()
    self._noteCreation(FilterKey, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9FilterKeyC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FilterKey::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#cleanup
    """
    #  void Qt3DRender::Render::FilterKey::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9FilterKey7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FilterKey::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterkey.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::FilterKey::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9FilterKey16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9FilterKey16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
