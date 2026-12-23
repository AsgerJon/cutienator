"""
QPalette binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpalette.h, Qt 6.12.0. Changes made here are lost, save
#  '_refuseCount', 'color', 'brush', 'setColor', 'setBrush', 'setColorGroup',
#  'setCurrentColorGroup', written by hand on 2026-12-23, and '_refuseCount',
#  written by hand on 2026-12-23, and 'isEqual', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
  from . import QBrush, QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QDataStream = WAIT['QDataStream']


class QPalette(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPalette: a plain Python object standing in front of
  one C++ QPalette.

  C++ hands a QPalette around as a copy, so every C++ QPalette behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPalette that has a ritual and that Python can call
  so far, 39 names in all: 'swap', 'currentColorGroup',
  'setCurrentColorGroup', 'color', 'brush', 'setColor', 'setBrush',
  'isBrushSet', 'setColorGroup', 'isEqual', 'windowText', 'button', 'light',
  'dark', 'mid', 'text', 'base', 'alternateBase', 'toolTipBase',
  'toolTipText', 'window', 'midlight', 'brightText', 'buttonText', 'shadow',
  'highlight', 'highlightedText', 'link', 'linkVisited', 'placeholderText',
  'accent', '__eq__', '__ne__', 'isCopyOf', 'cacheKey', 'resolve',
  'resolveMask', 'setResolveMask', '__rlshift__'. It can be made from Python,
  in 7 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPalette::~QPalette()': the destructor: Python removes its C++
    QPalette by it, and has no other use for it.
  - Qt's 'QPalette &QPalette::operator=(const QPalette &palette)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPalette::QPalette(QPalette &&other)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QPalette &QPalette::operator=(QPalette &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QVariant QPalette::operator QVariant() const': an operator Python
    has no name for.

  What has no ritual
  ------------------

  7 of the 62 functions Qt declares: 7 not a gap.

  What to expect
  --------------

  - The C++ QPalette is created by 'QPalette(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QPalette back gives a copy the ritual made for
    Python, in a new cute QPalette.
  """

  #  The enums Qt writes inside QPalette, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class ColorGroup(CuteNum):
    """
    The enum 'QPalette::ColorGroup' of Qt, with the 7 names Qt gives in it.
    """

    Active = Kee[int](0)
    Disabled = Kee[int](1)
    Inactive = Kee[int](2)
    NColorGroups = Kee[int](3)
    Current = Kee[int](4)
    All = Kee[int](5)
    Normal = Kee[int](0)

  class ColorRole(CuteNum):
    """
    The enum 'QPalette::ColorRole' of Qt, with the 23 names Qt gives in it.
    """

    WindowText = Kee[int](0)
    Button = Kee[int](1)
    Light = Kee[int](2)
    Midlight = Kee[int](3)
    Dark = Kee[int](4)
    Mid = Kee[int](5)
    Text = Kee[int](6)
    BrightText = Kee[int](7)
    ButtonText = Kee[int](8)
    Base = Kee[int](9)
    Window = Kee[int](10)
    Shadow = Kee[int](11)
    Highlight = Kee[int](12)
    HighlightedText = Kee[int](13)
    Link = Kee[int](14)
    LinkVisited = Kee[int](15)
    AlternateBase = Kee[int](16)
    NoRole = Kee[int](17)
    ToolTipBase = Kee[int](18)
    ToolTipText = Kee[int](19)
    PlaceholderText = Kee[int](20)
    Accent = Kee[int](21)
    NColorRoles = Kee[int](22)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseCount(
      role: Optional[ColorRole] = None,
      group: Optional[ColorGroup] = None,
  ) -> None:
    """
    Refuses 'NColorRoles' and 'NColorGroups', which are no role and no group
    but say how many there are: Qt reads and writes the brush at that place
    without a look, past the last one. By hand on 2026-12-23 (the ledger's
    P247).

    Raises
    ------

    ValueError
      It is one of them.
    """
    CuteMixin._refuseNameless(role, group)
    if role is not None and (
        role.value == QPalette.ColorRole.NColorRoles.value):
      infoSpec = """'NColorRoles' is no color role: it says how many there
      are, and Qt would read past the last one."""
      raise ValueError(' '.join(infoSpec.split()))
    if group is not None and (
        group.value == QPalette.ColorGroup.NColorGroups.value):
      infoSpec = """'NColorGroups' is no color group: it says how many there
      are, and Qt would read past the last one."""
      raise ValueError(' '.join(infoSpec.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPalette'

  #  What C++ makes a QPalette of, unasked, where a QPalette is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QPalette is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QColor', 'Qt.GlobalColor',)

  #  Qt's '~QPalette()'. Naming it makes this a value class: Python owns
  #  every C++ QPalette behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QPaletteD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def currentColorGroup(self) -> ColorGroup:
    """
    Calls Qt's 'ColorGroup QPalette::currentColorGroup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#currentColorGroup

    Returns
    -------

    ColorGroup
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ColorGroup(number)'
      gives.
    """
    #  ColorGroup QPalette::currentColorGroup() const
    return QPalette.ColorGroup(self.uglySide.call(
        'ritual_ZNK8QPalette17currentColorGroupEv',
    ))

  @overload(ColorGroup, ColorRole)
  def color(self, cg: ColorGroup, cr: ColorRole) -> QColor:
    """
    Calls Qt's 'const QColor &QPalette::color(ColorGroup cg, ColorRole cr)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#color

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    cr : ColorRole
      Passed on as its number.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'cg' is 'NColorGroups' or 'cr' is 'NColorRoles', which say how many
      there are.
    """
    #  const QColor &QPalette::color(ColorGroup cg, ColorRole cr) const
    self._refuseCount(cr, cg)
    address = self.uglySide.call(
        'ritual_ZNK8QPalette5colorENS_10ColorGroupENS_9ColorRoleE',
        cg.value, cr.value,
    )
    from . import QColor
    return QColor._cuteOwning(address)

  @overload(ColorRole)
  def color(self, cr: ColorRole) -> QColor:
    """
    Calls Qt's 'const QColor &QPalette::color(ColorRole cr) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#color

    Parameters
    ----------

    cr : ColorRole
      Passed on as its number.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'cr' is 'NColorRoles', which says how many there are.
    """
    #  const QColor &QPalette::color(ColorRole cr) const
    self._refuseCount(cr)
    address = self.uglySide.call(
        'ritual_ZNK8QPalette5colorENS_9ColorRoleE', cr.value,
    )
    from . import QColor
    return QColor._cuteOwning(address)

  @overload(ColorGroup, ColorRole)
  def brush(self, cg: ColorGroup, cr: ColorRole) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::brush(ColorGroup cg, ColorRole cr)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#brush

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    cr : ColorRole
      Passed on as its number.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'cg' is 'NColorGroups' or 'cr' is 'NColorRoles', which say how many
      there are.
    """
    #  const QBrush &QPalette::brush(ColorGroup cg, ColorRole cr) const
    self._refuseCount(cr, cg)
    address = self.uglySide.call(
        'ritual_ZNK8QPalette5brushENS_10ColorGroupENS_9ColorRoleE',
        cg.value, cr.value,
    )
    from . import QBrush
    return QBrush._cuteOwning(address)

  @overload(ColorRole)
  def brush(self, cr: ColorRole) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::brush(ColorRole cr) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#brush

    Parameters
    ----------

    cr : ColorRole
      Passed on as its number.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'cr' is 'NColorRoles', which says how many there are.
    """
    #  const QBrush &QPalette::brush(ColorRole cr) const
    self._refuseCount(cr)
    address = self.uglySide.call(
        'ritual_ZNK8QPalette5brushENS_9ColorRoleE', cr.value,
    )
    from . import QBrush
    return QBrush._cuteOwning(address)

  @overload(ColorGroup, ColorRole)
  def isBrushSet(self, cg: ColorGroup, cr: ColorRole) -> bool:
    """
    Calls Qt's 'bool QPalette::isBrushSet(ColorGroup cg, ColorRole cr)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#isBrushSet

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    cr : ColorRole
      Passed on as its number.
    """
    #  bool QPalette::isBrushSet(ColorGroup cg, ColorRole cr) const
    return self.uglySide.call(
        'ritual_ZNK8QPalette10isBrushSetENS_10ColorGroupENS_9ColorRoleE',
        cg.value, cr.value,
    )

  @overload(ColorGroup, ColorGroup)
  def isEqual(self, cr1: ColorGroup, cr2: ColorGroup) -> bool:
    """
    Calls Qt's 'bool QPalette::isEqual(ColorGroup cr1, ColorGroup cr2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#isEqual

    Parameters
    ----------

    cr1 : ColorGroup
      Passed on as its number.

    cr2 : ColorGroup
      Passed on as its number.
    """
    #  bool QPalette::isEqual(ColorGroup cr1, ColorGroup cr2) const
    CuteMixin._refuseNameless(cr1, cr2)
    return self.uglySide.call(
        'ritual_ZNK8QPalette7isEqualENS_10ColorGroupES0_',
        cr1.value, cr2.value,
    )

  def windowText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::windowText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#windowText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::windowText() const
    address = self.uglySide.call('ritual_ZNK8QPalette10windowTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def button(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::button() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#button

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::button() const
    address = self.uglySide.call('ritual_ZNK8QPalette6buttonEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def light(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::light() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#light

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::light() const
    address = self.uglySide.call('ritual_ZNK8QPalette5lightEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def dark(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::dark() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#dark

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::dark() const
    address = self.uglySide.call('ritual_ZNK8QPalette4darkEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def mid(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::mid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#mid

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::mid() const
    address = self.uglySide.call('ritual_ZNK8QPalette3midEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def text(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#text

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::text() const
    address = self.uglySide.call('ritual_ZNK8QPalette4textEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def base(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::base() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#base

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::base() const
    address = self.uglySide.call('ritual_ZNK8QPalette4baseEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def alternateBase(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::alternateBase() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#alternateBase

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::alternateBase() const
    address = self.uglySide.call('ritual_ZNK8QPalette13alternateBaseEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def toolTipBase(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::toolTipBase() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#toolTipBase

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::toolTipBase() const
    address = self.uglySide.call('ritual_ZNK8QPalette11toolTipBaseEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def toolTipText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::toolTipText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#toolTipText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::toolTipText() const
    address = self.uglySide.call('ritual_ZNK8QPalette11toolTipTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def window(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::window() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#window

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::window() const
    address = self.uglySide.call('ritual_ZNK8QPalette6windowEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def midlight(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::midlight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#midlight

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::midlight() const
    address = self.uglySide.call('ritual_ZNK8QPalette8midlightEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def brightText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::brightText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#brightText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::brightText() const
    address = self.uglySide.call('ritual_ZNK8QPalette10brightTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def buttonText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::buttonText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#buttonText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::buttonText() const
    address = self.uglySide.call('ritual_ZNK8QPalette10buttonTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def shadow(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::shadow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#shadow

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::shadow() const
    address = self.uglySide.call('ritual_ZNK8QPalette6shadowEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def highlight(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::highlight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#highlight

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::highlight() const
    address = self.uglySide.call('ritual_ZNK8QPalette9highlightEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def highlightedText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::highlightedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#highlightedText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::highlightedText() const
    address = self.uglySide.call('ritual_ZNK8QPalette15highlightedTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def link(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::link() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#link

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::link() const
    address = self.uglySide.call('ritual_ZNK8QPalette4linkEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def linkVisited(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::linkVisited() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#linkVisited

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::linkVisited() const
    address = self.uglySide.call('ritual_ZNK8QPalette11linkVisitedEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def placeholderText(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::placeholderText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#placeholderText

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::placeholderText() const
    address = self.uglySide.call('ritual_ZNK8QPalette15placeholderTextEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def accent(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QPalette::accent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#accent

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QPalette::accent() const
    address = self.uglySide.call('ritual_ZNK8QPalette6accentEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  @overload(THIS)
  def isCopyOf(self, p: QPalette) -> bool:
    """
    Calls Qt's 'bool QPalette::isCopyOf(const QPalette &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#isCopyOf

    Parameters
    ----------

    p : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  bool QPalette::isCopyOf(const QPalette &p) const
    return self.uglySide.call(
        'ritual_ZNK8QPalette8isCopyOfERKS_', self._valueOf(p),
    )

  def cacheKey(self) -> int:
    """
    Calls Qt's 'qint64 QPalette::cacheKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#cacheKey
    """
    #  qint64 QPalette::cacheKey() const
    return self.uglySide.call('ritual_ZNK8QPalette8cacheKeyEv')

  @overload(THIS)
  def resolve(self, other: QPalette) -> QPalette:
    """
    Calls Qt's 'QPalette QPalette::resolve(const QPalette &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#resolve

    Parameters
    ----------

    other : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QPalette::resolve(const QPalette &other) const
    address = self.uglySide.call(
        'ritual_ZNK8QPalette7resolveERKS_', self._valueOf(other),
    )
    return QPalette._cuteOwning(address)

  def resolveMask(self) -> int:
    """
    Calls Qt's 'ResolveMask QPalette::resolveMask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#resolveMask
    """
    #  ResolveMask QPalette::resolveMask() const
    return self.uglySide.call('ritual_ZNK8QPalette11resolveMaskEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(ColorGroup)
  def setCurrentColorGroup(self, cg: ColorGroup) -> None:
    """
    Calls Qt's 'void QPalette::setCurrentColorGroup(ColorGroup cg)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setCurrentColorGroup

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    Raises
    ------

    ValueError
      'cg' is no group with brushes of its own: 'Current', 'All' or
      'NColorGroups'.
    """
    #  void QPalette::setCurrentColorGroup(ColorGroup cg)
    if not 0 <= cg.value < QPalette.ColorGroup.NColorGroups.value:
      infoSpec = """The current color group is Active, Disabled or Inactive,
      not '%s': Qt would read the brushes of a group that is not there."""
      raise ValueError(' '.join((infoSpec % cg.name).split()))
    self.uglySide.call(
        'ritual_ZN8QPalette20setCurrentColorGroupENS_10ColorGroupE',
        cg.value,
    )

  @overload(ColorGroup, ColorRole, QColor)
  def setColor(self, cg: ColorGroup, cr: ColorRole, color: QColor) -> None:
    """
    Calls Qt's 'void QPalette::setColor(ColorGroup cg, ColorRole cr, const
    QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setColor

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    cr : ColorRole
      Passed on as its number.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    ValueError
      'cg' is 'NColorGroups' or 'cr' is 'NColorRoles', which say how many
      there are.
    """
    #  void QPalette::setColor(ColorGroup cg, ColorRole cr, const QColor
    #      &color)
    self._refuseCount(cr, cg)
    self.uglySide.call(
        'ritual_ZN8QPalette8setColorENS_10ColorGroupENS_9ColorRoleERK6QColo'
        'r',
        cg.value, cr.value, self._valueOf(color),
    )

  @overload(ColorRole, QColor)
  def setColor(self, cr: ColorRole, color: QColor) -> None:
    """
    Calls Qt's 'void QPalette::setColor(ColorRole cr, const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setColor

    Parameters
    ----------

    cr : ColorRole
      Passed on as its number.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    ValueError
      'cr' is 'NColorRoles', which says how many there are.
    """
    #  void QPalette::setColor(ColorRole cr, const QColor &color)
    self._refuseCount(cr)
    self.uglySide.call(
        'ritual_ZN8QPalette8setColorENS_9ColorRoleERK6QColor',
        cr.value, self._valueOf(color),
    )

  @overload(ColorRole, QBrush)
  def setBrush(self, cr: ColorRole, brush: QBrush) -> None:
    """
    Calls Qt's 'void QPalette::setBrush(ColorRole cr, const QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setBrush

    Parameters
    ----------

    cr : ColorRole
      Passed on as its number.

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    Raises
    ------

    ValueError
      'cr' is 'NColorRoles', which says how many there are.
    """
    #  void QPalette::setBrush(ColorRole cr, const QBrush &brush)
    self._refuseCount(cr)
    self.uglySide.call(
        'ritual_ZN8QPalette8setBrushENS_9ColorRoleERK6QBrush',
        cr.value, self._valueOf(brush),
    )

  @overload(ColorGroup, ColorRole, QBrush)
  def setBrush(self, cg: ColorGroup, cr: ColorRole, brush: QBrush) -> None:
    """
    Calls Qt's 'void QPalette::setBrush(ColorGroup cg, ColorRole cr, const
    QBrush &brush)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setBrush

    Parameters
    ----------

    cg : ColorGroup
      Passed on as its number.

    cr : ColorRole
      Passed on as its number.

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    Raises
    ------

    ValueError
      'cg' is 'NColorGroups' or 'cr' is 'NColorRoles', which say how many
      there are.
    """
    #  void QPalette::setBrush(ColorGroup cg, ColorRole cr, const QBrush
    #      &brush)
    self._refuseCount(cr, cg)
    self.uglySide.call(
        'ritual_ZN8QPalette8setBrushENS_10ColorGroupENS_9ColorRoleERK6QBrus'
        'h',
        cg.value, cr.value, self._valueOf(brush),
    )

  @overload(
      ColorGroup, QBrush, QBrush, QBrush, QBrush, QBrush, QBrush, QBrush,
      QBrush, QBrush,
  )
  def setColorGroup(
      self,
      cr: ColorGroup,
      windowText: QBrush,
      button: QBrush,
      light: QBrush,
      dark: QBrush,
      mid: QBrush,
      text: QBrush,
      bright_text: QBrush,
      base: QBrush,
      window: QBrush,
  ) -> None:
    """
    Calls Qt's 'void QPalette::setColorGroup(ColorGroup cr, const QBrush
    &windowText, const QBrush &button, const QBrush &light, const QBrush
    &dark, const QBrush &mid, const QBrush &text, const QBrush &bright_text,
    const QBrush &base, const QBrush &window)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setColorGroup

    Parameters
    ----------

    cr : ColorGroup
      Passed on as its number.

    windowText : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    button : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    light : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    dark : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    mid : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    text : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    bright_text : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    base : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    window : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    Raises
    ------

    ValueError
      'cr' is 'NColorGroups', which says how many there are.
    """
    #  void QPalette::setColorGroup(ColorGroup cr, const QBrush &windowText,
    #      const QBrush &button, const QBrush &light, const QBrush &dark,
    #      const QBrush &mid, const QBrush &text, const QBrush &bright_text,
    #      const QBrush &base, const QBrush &window)
    self._refuseCount(None, cr)
    self.uglySide.call(
        'ritual_ZN8QPalette13setColorGroupENS_10ColorGroupERK6QBrushS3_S3_S'
        '3_S3_S3_S3_S3_S3_',
        cr.value, self._valueOf(windowText), self._valueOf(button),
        self._valueOf(light), self._valueOf(dark), self._valueOf(mid),
        self._valueOf(text), self._valueOf(bright_text), self._valueOf(base),
        self._valueOf(window),
    )

  @overload(int)
  def setResolveMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QPalette::setResolveMask(ResolveMask mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#setResolveMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QPalette::setResolveMask(ResolveMask mask)
    self.uglySide.call('ritual_ZN8QPalette14setResolveMaskEy', mask)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPalette:
    """
    Gives a new QPalette made by Qt's copy constructor: a C++ QPalette of its
    own, which Python owns, holding what this one holds.
    """
    return QPalette(self)

  def __deepcopy__(self, memo: dict) -> QPalette:
    """As '__copy__': C++ copies a QPalette whole."""
    return QPalette(self)

  @overload(THIS)
  def __eq__(self, p: QPalette) -> bool:
    """
    Calls Qt's 'bool QPalette::operator==(const QPalette &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#operator==

    Parameters
    ----------

    p : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  bool QPalette::operator==(const QPalette &p) const
    return self.uglySide.call('ritual_ZNK8QPaletteeqERKS_', self._valueOf(p))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, p: QPalette) -> bool:
    """
    Calls Qt's 'bool QPalette::operator!=(const QPalette &p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#operator!=

    Parameters
    ----------

    p : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  bool QPalette::operator!=(const QPalette &p) const
    return self.uglySide.call('ritual_ZNK8QPaletteneERKS_', self._valueOf(p))

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rlshift__(self, s: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &s, const QPalette &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#operator<<

    Parameters
    ----------

    s : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &s, const QPalette &p)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK8QPalette',
        CuteMixin._addressOf(s), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QPalette::QPalette()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette
    """
    #  QPalette::QPalette()
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1Ev',
    ))

  @overload(QColor)
  def __init__(self, button: QColor) -> None:
    """
    Calls Qt's 'QPalette::QPalette(const QColor &button)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    button : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QPalette::QPalette(const QColor &button)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1ERK6QColor', self._valueOf(button),
    ))
    self._getUglySide()

  @overload(Qt.GlobalColor)
  def __init__(self, button: Qt.GlobalColor) -> None:
    """
    Notes what was given, for Qt's 'QPalette::QPalette(Qt::GlobalColor
    button)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    button : Qt.GlobalColor
      Passed on as its number.
    """
    #  QPalette::QPalette(Qt::GlobalColor button)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1EN2Qt11GlobalColorE', button.value,
    ))

  @overload(QColor, QColor)
  def __init__(self, button: QColor, window: QColor) -> None:
    """
    Calls Qt's 'QPalette::QPalette(const QColor &button, const QColor
    &window)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    button : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    window : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QPalette::QPalette(const QColor &button, const QColor &window)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1ERK6QColorS2_',
        self._valueOf(button), self._valueOf(window),
    ))
    self._getUglySide()

  @overload(
      QBrush, QBrush, QBrush, QBrush, QBrush, QBrush, QBrush, QBrush, QBrush,
  )
  def __init__(
      self,
      windowText: QBrush,
      button: QBrush,
      light: QBrush,
      dark: QBrush,
      mid: QBrush,
      text: QBrush,
      bright_text: QBrush,
      base: QBrush,
      window: QBrush,
  ) -> None:
    """
    Calls Qt's 'QPalette::QPalette(const QBrush &windowText, const QBrush
    &button, const QBrush &light, const QBrush &dark, const QBrush &mid,
    const QBrush &text, const QBrush &bright_text, const QBrush &base, const
    QBrush &window)' at once, as C++ does: Qt reads what it is handed as it
    is now.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    windowText : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    button : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    light : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    dark : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    mid : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    text : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    bright_text : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    base : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    window : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  QPalette::QPalette(const QBrush &windowText, const QBrush &button,
    #      const QBrush &light, const QBrush &dark, const QBrush &mid, const
    #      QBrush &text, const QBrush &bright_text, const QBrush &base, const
    #      QBrush &window)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1ERK6QBrushS2_S2_S2_S2_S2_S2_S2_S2_',
        self._valueOf(windowText), self._valueOf(button),
        self._valueOf(light), self._valueOf(dark), self._valueOf(mid),
        self._valueOf(text), self._valueOf(bright_text), self._valueOf(base),
        self._valueOf(window),
    ))
    self._getUglySide()

  @overload(QColor, QColor, QColor, QColor, QColor, QColor, QColor)
  def __init__(
      self,
      windowText: QColor,
      window: QColor,
      light: QColor,
      dark: QColor,
      mid: QColor,
      text: QColor,
      base: QColor,
  ) -> None:
    """
    Calls Qt's 'QPalette::QPalette(const QColor &windowText, const QColor
    &window, const QColor &light, const QColor &dark, const QColor &mid,
    const QColor &text, const QColor &base)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    windowText : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    window : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    light : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    dark : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    mid : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    text : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    base : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QPalette::QPalette(const QColor &windowText, const QColor &window,
    #      const QColor &light, const QColor &dark, const QColor &mid, const
    #      QColor &text, const QColor &base)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1ERK6QColorS2_S2_S2_S2_S2_S2_',
        self._valueOf(windowText), self._valueOf(window),
        self._valueOf(light), self._valueOf(dark), self._valueOf(mid),
        self._valueOf(text), self._valueOf(base),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, palette: QPalette) -> None:
    """
    Calls Qt's 'QPalette::QPalette(const QPalette &palette)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#QPalette

    Parameters
    ----------

    palette : QPalette
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own.
    """
    #  QPalette::QPalette(const QPalette &palette)
    self._noteCreation(QPalette, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPaletteC1ERKS_', self._valueOf(palette),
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

  @overload(THIS)
  def swap(self, other: QPalette) -> None:
    """
    Calls Qt's 'void QPalette::swap(QPalette &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpalette.html#swap

    Parameters
    ----------

    other : QPalette
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPalette::swap(QPalette &other)
    self.uglySide.call('ritual_ZN8QPalette4swapERS_', self._valueOf(other))
