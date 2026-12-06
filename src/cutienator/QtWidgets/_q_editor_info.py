"""
QEditorInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractitemview_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QEditorInfo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEditorInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEditorInfo: a plain Python object standing in front
  of one C++ QEditorInfo.

  C++ hands a QEditorInfo around as a copy, so every C++ QEditorInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QEditorInfo yet. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QEditorInfo that Python can read
  are attributes, 2 in all: 'widget', 'isStatic'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEditorInfo::~QEditorInfo()': the destructor: Python removes its
    C++ QEditorInfo by it, and has no other use for it.
  - Qt's 'writes the data member QPointer<QWidget> QEditorInfo::widget': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QEditorInfo is created at the first use, not by
    'QEditorInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEditorInfo back gives a copy the ritual made for
    Python, in a new cute QEditorInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEditorInfo'

  #  Qt's '~QEditorInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QEditorInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QEditorInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEditorInfo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  widget = Field()
  isStatic = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QEditorInfo::widget'.
    """
    #  reads the data member QPointer<QWidget> QEditorInfo::widget
    address = self.uglySide.call('ritual_get_11QEditorInfo6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @isStatic.GET
  def _getIsStatic(self) -> bool:
    """
    Reads Qt's data member 'bool QEditorInfo::isStatic'.
    """
    #  reads the data member bool QEditorInfo::isStatic
    return self.uglySide.call('ritual_get_11QEditorInfo8isStatic')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isStatic.SET
  def _setIsStatic(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEditorInfo::isStatic'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isStatic', value, bool)
    #  writes the data member bool QEditorInfo::isStatic
    self.uglySide.call('ritual_set_11QEditorInfo8isStatic', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QEditorInfo:
    """
    Gives a new QEditorInfo made by Qt's copy constructor: a C++ QEditorInfo
    of its own, which Python owns, holding what this one holds.
    """
    return QEditorInfo(self)

  def __deepcopy__(self, memo: dict) -> QEditorInfo:
    """As '__copy__': C++ copies a QEditorInfo whole."""
    return QEditorInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWidget, bool)
  @overload(NoneType, bool)
  def __init__(self, e: Optional[QWidget], s: bool) -> None:
    """
    Notes what was given, for Qt's 'QEditorInfo::QEditorInfo(QWidget *e, bool
    s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeditorinfo.html#QEditorInfo

    Parameters
    ----------

    e : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    s : bool
      Passed on as it is.
    """
    #  QEditorInfo::QEditorInfo(QWidget *e, bool s)
    self._noteCreation(QEditorInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QEditorInfoC1EP7QWidgetb',
        self._addressOf(e), s,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QEditorInfo::QEditorInfo()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeditorinfo.html#QEditorInfo
    """
    #  QEditorInfo::QEditorInfo()
    self._noteCreation(QEditorInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QEditorInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QEditorInfo) -> None:
    """
    Notes what was given, for Qt's 'QEditorInfo::QEditorInfo(const
    QEditorInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qeditorinfo.html#QEditorInfo

    Parameters
    ----------

    other : QEditorInfo
      Passed on as a value: Qt reads the C++ QEditorInfo, which stays
      Python's own.
    """
    #  QEditorInfo::QEditorInfo(const QEditorInfo &other)
    self._noteCreation(QEditorInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QEditorInfoC1ERKS_', self._valueOf(other),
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


#  Qt's 'QHash<QPersistentModelIndex, QEditorInfo>', which
#  'QHash[QPersistentModelIndex, QEditorInfo]' gives. It is completed here,
#  in the file of the class whose rituals it has. Qt has a name of its own
#  for it.
from ..QtCore import QPersistentModelIndex
QIndexEditorHash = QHash.createSpecialization(
    QPersistentModelIndex, QEditorInfo, 'value',
    keyCrossing='value',
    name='QIndexEditorHash',
    make='ritual_map_make_QHash_QPersistentModelIndex_QEditorInfo',
    put='ritual_map_put_QHash_QPersistentModelIndex_QEditorInfo',
    size='ritual_map_size_QHash_QPersistentModelIndex_QEditorInfo',
    key='ritual_map_key_QHash_QPersistentModelIndex_QEditorInfo',
    value='ritual_map_value_QHash_QPersistentModelIndex_QEditorInfo',
    has='ritual_map_has_QHash_QPersistentModelIndex_QEditorInfo',
    get='ritual_map_get_QHash_QPersistentModelIndex_QEditorInfo',
    drop='ritual_map_drop_QHash_QPersistentModelIndex_QEditorInfo',
)
