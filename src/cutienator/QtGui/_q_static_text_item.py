"""
QStaticTextItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QStaticTextItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

  from . import QFontEngine, QStaticTextUserData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFontEngine = WAIT['QFontEngine']
  QStaticTextUserData = WAIT['QStaticTextUserData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStaticTextItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStaticTextItem: a plain Python object standing in
  front of one C++ QStaticTextItem.

  C++ hands a QStaticTextItem around as a copy, so every C++ QStaticTextItem
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QStaticTextItem that has a ritual and that Python
  can call so far, 4 names in all: 'setUserData', 'userData',
  'setFontEngine', 'fontEngine'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QStaticTextItem that Python can read
  are attributes, 6 in all: 'numGlyphs', 'font', 'color',
  'useBackendOptimizations', 'userDataNeedsUpdate', 'usesRawFont'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStaticTextItem::~QStaticTextItem()': the destructor: Python
    removes its C++ QStaticTextItem by it, and has no other use for it.
  - Qt's 'writes the data member char
    QStaticTextItem::useBackendOptimizations': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member char QStaticTextItem::userDataNeedsUpdate':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member char QStaticTextItem::usesRawFont': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QStaticTextItem is created at the first use, not by
    'QStaticTextItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStaticTextItem back gives a copy the ritual made for
    Python, in a new cute QStaticTextItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStaticTextItem'

  #  Qt's '~QStaticTextItem()'. Naming it makes this a value class: Python
  #  owns every C++ QStaticTextItem behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QStaticTextItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStaticTextItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  numGlyphs = Field()
  font = Field()
  color = Field()
  useBackendOptimizations = Field()
  userDataNeedsUpdate = Field()
  usesRawFont = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numGlyphs.GET
  def _getNumGlyphs(self) -> int:
    """
    Reads Qt's data member 'int QStaticTextItem::numGlyphs'.
    """
    #  reads the data member int QStaticTextItem::numGlyphs
    return self.uglySide.call('ritual_get_15QStaticTextItem9numGlyphs')

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QStaticTextItem::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStaticTextItem. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QStaticTextItem::font
    address = self.uglySide.call('ritual_get_15QStaticTextItem4font')
    from . import QFont
    return QFont._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QStaticTextItem::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QStaticTextItem. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QStaticTextItem::color
    address = self.uglySide.call('ritual_get_15QStaticTextItem5color')
    from . import QColor
    return QColor._cuteInside(address, self)

  @useBackendOptimizations.GET
  def _getUseBackendOptimizations(self) -> str:
    """
    Reads Qt's data member 'char QStaticTextItem::useBackendOptimizations'.
    """
    #  reads the data member char QStaticTextItem::useBackendOptimizations
    letter = self.uglySide.call(
        'ritual_get_15QStaticTextItem23useBackendOptimizations',
    )
    return letter.decode('latin-1')

  @userDataNeedsUpdate.GET
  def _getUserDataNeedsUpdate(self) -> str:
    """
    Reads Qt's data member 'char QStaticTextItem::userDataNeedsUpdate'.
    """
    #  reads the data member char QStaticTextItem::userDataNeedsUpdate
    letter = self.uglySide.call(
        'ritual_get_15QStaticTextItem19userDataNeedsUpdate',
    )
    return letter.decode('latin-1')

  @usesRawFont.GET
  def _getUsesRawFont(self) -> str:
    """
    Reads Qt's data member 'char QStaticTextItem::usesRawFont'.
    """
    #  reads the data member char QStaticTextItem::usesRawFont
    letter = self.uglySide.call('ritual_get_15QStaticTextItem11usesRawFont')
    return letter.decode('latin-1')

  def userData(self) -> Optional[QStaticTextUserData]:
    """
    Calls Qt's 'QStaticTextUserData *QStaticTextItem::userData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextitem.html#userData

    Returns
    -------

    Optional[QStaticTextUserData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStaticTextUserData *QStaticTextItem::userData() const
    address = self.uglySide.call('ritual_ZNK15QStaticTextItem8userDataEv')
    from . import QStaticTextUserData
    return QStaticTextUserData._cuteAt(address)

  def fontEngine(self) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QStaticTextItem::fontEngine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextitem.html#fontEngine

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QStaticTextItem::fontEngine() const
    address = self.uglySide.call('ritual_ZNK15QStaticTextItem10fontEngineEv')
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @numGlyphs.SET
  def _setNumGlyphs(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStaticTextItem::numGlyphs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numGlyphs', value, int)
    #  writes the data member int QStaticTextItem::numGlyphs
    self.uglySide.call('ritual_set_15QStaticTextItem9numGlyphs', value)

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QStaticTextItem::font'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QStaticTextItem::font
    self.uglySide.call(
        'ritual_set_15QStaticTextItem4font', self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QStaticTextItem::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QStaticTextItem::color
    self.uglySide.call(
        'ritual_set_15QStaticTextItem5color', self._valueOf(value),
    )

  @overload(QStaticTextUserData)
  @overload(NoneType)
  def setUserData(self, newUserData: Optional[QStaticTextUserData]) -> None:
    """
    Calls Qt's 'void QStaticTextItem::setUserData(QStaticTextUserData
    *newUserData)'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextitem.html#setUserData

    Parameters
    ----------

    newUserData : Optional[QStaticTextUserData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStaticTextItem::setUserData(QStaticTextUserData *newUserData)
    self.uglySide.call(
        'ritual_ZN15QStaticTextItem11setUserDataEP19QStaticTextUserData',
        self._addressOf(newUserData),
    )

  @overload(QFontEngine)
  @overload(NoneType)
  def setFontEngine(self, fe: Optional[QFontEngine]) -> None:
    """
    Calls Qt's 'void QStaticTextItem::setFontEngine(QFontEngine *fe)'.

    Qt's own words: https://doc.qt.io/qt-6/qstatictextitem.html#setFontEngine

    Parameters
    ----------

    fe : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStaticTextItem::setFontEngine(QFontEngine *fe)
    self.uglySide.call(
        'ritual_ZN15QStaticTextItem13setFontEngineEP11QFontEngine',
        self._addressOf(fe),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStaticTextItem:
    """
    Gives a new QStaticTextItem made by Qt's copy constructor: a C++
    QStaticTextItem of its own, which Python owns, holding what this one
    holds.
    """
    return QStaticTextItem(self)

  def __deepcopy__(self, memo: dict) -> QStaticTextItem:
    """As '__copy__': C++ copies a QStaticTextItem whole."""
    return QStaticTextItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStaticTextItem::QStaticTextItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextitem.html#QStaticTextItem
    """
    #  QStaticTextItem::QStaticTextItem()
    self._noteCreation(QStaticTextItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QStaticTextItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStaticTextItem) -> None:
    """
    Notes what was given, for Qt's 'QStaticTextItem::QStaticTextItem(const
    QStaticTextItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstatictextitem.html#QStaticTextItem

    Parameters
    ----------

    other : QStaticTextItem
      Passed on as a value: Qt reads the C++ QStaticTextItem, which stays
      Python's own.
    """
    #  QStaticTextItem::QStaticTextItem(const QStaticTextItem &other)
    self._noteCreation(QStaticTextItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QStaticTextItemC1ERKS_', self._valueOf(other),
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
