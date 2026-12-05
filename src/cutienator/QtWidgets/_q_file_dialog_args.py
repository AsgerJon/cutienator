"""
QFileDialogArgs binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFileDialogArgs to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QFileDialog

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileDialogArgs(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFileDialogArgs: a plain Python object standing in
  front of one C++ QFileDialogArgs.

  C++ hands a QFileDialogArgs around as a copy, so every C++ QFileDialogArgs
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFileDialogArgs yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QFileDialogArgs that Python
  can read are attributes, 7 in all: 'parent', 'caption', 'directory',
  'selection', 'filter', 'mode', 'options'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFileDialogArgs::~QFileDialogArgs()': the destructor: Python
    removes its C++ QFileDialogArgs by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QFileDialogArgs is created at the first use, not by
    'QFileDialogArgs(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFileDialogArgs back gives a copy the ritual made for
    Python, in a new cute QFileDialogArgs.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileDialogArgs'

  #  Qt's '~QFileDialogArgs()'. Naming it makes this a value class: Python
  #  owns every C++ QFileDialogArgs behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QFileDialogArgsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileDialogArgs, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parent = Field()
  caption = Field()
  directory = Field()
  selection = Field()
  filter = Field()
  mode = Field()
  options = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.GET
  def _getParent(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QFileDialogArgs::parent'.
    """
    #  reads the data member QWidget * QFileDialogArgs::parent
    address = self.uglySide.call('ritual_get_15QFileDialogArgs6parent')
    from . import QWidget
    return QWidget._cuteAt(address)

  @caption.GET
  def _getCaption(self) -> str:
    """
    Reads Qt's data member 'QString QFileDialogArgs::caption'.
    """
    #  reads the data member QString QFileDialogArgs::caption
    return self.uglySide.call('ritual_get_15QFileDialogArgs7caption')

  @directory.GET
  def _getDirectory(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QFileDialogArgs::directory' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QFileDialogArgs. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QFileDialogArgs::directory
    address = self.uglySide.call('ritual_get_15QFileDialogArgs9directory')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @selection.GET
  def _getSelection(self) -> str:
    """
    Reads Qt's data member 'QString QFileDialogArgs::selection'.
    """
    #  reads the data member QString QFileDialogArgs::selection
    return self.uglySide.call('ritual_get_15QFileDialogArgs9selection')

  @filter.GET
  def _getFilter(self) -> str:
    """
    Reads Qt's data member 'QString QFileDialogArgs::filter'.
    """
    #  reads the data member QString QFileDialogArgs::filter
    return self.uglySide.call('ritual_get_15QFileDialogArgs6filter')

  @mode.GET
  def _getMode(self) -> QFileDialog.FileMode:
    """
    Reads Qt's data member 'QFileDialog::FileMode QFileDialogArgs::mode'.
    """
    #  reads the data member QFileDialog::FileMode QFileDialogArgs::mode
    return QFileDialog.FileMode(self.uglySide.call(
        'ritual_get_15QFileDialogArgs4mode',
    ))

  @options.GET
  def _getOptions(self) -> QFileDialog.Options:
    """
    Reads Qt's data member 'QFileDialog::Options QFileDialogArgs::options'.
    """
    #  reads the data member QFileDialog::Options QFileDialogArgs::options
    return QFileDialog.Options(self.uglySide.call(
        'ritual_get_15QFileDialogArgs7options',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.SET
  def _setParent(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QFileDialogArgs::parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('parent', value, QWidget, NoneType)
    #  writes the data member QWidget * QFileDialogArgs::parent
    self.uglySide.call(
        'ritual_set_15QFileDialogArgs6parent', self._addressOf(value),
    )

  @caption.SET
  def _setCaption(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileDialogArgs::caption'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('caption', value, str)
    #  writes the data member QString QFileDialogArgs::caption
    self.uglySide.call('ritual_set_15QFileDialogArgs7caption', value)

  @directory.SET
  def _setDirectory(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QFileDialogArgs::directory'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('directory', value, QUrl)
    #  writes the data member QUrl QFileDialogArgs::directory
    self.uglySide.call(
        'ritual_set_15QFileDialogArgs9directory', self._valueOf(value),
    )

  @selection.SET
  def _setSelection(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileDialogArgs::selection'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('selection', value, str)
    #  writes the data member QString QFileDialogArgs::selection
    self.uglySide.call('ritual_set_15QFileDialogArgs9selection', value)

  @filter.SET
  def _setFilter(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QFileDialogArgs::filter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('filter', value, str)
    #  writes the data member QString QFileDialogArgs::filter
    self.uglySide.call('ritual_set_15QFileDialogArgs6filter', value)

  @mode.SET
  def _setMode(self, value: QFileDialog.FileMode) -> None:
    """
    Writes Qt's data member 'QFileDialog::FileMode QFileDialogArgs::mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFileDialog.FileMode):
      raise TypeException('mode', value, QFileDialog.FileMode)
    #  writes the data member QFileDialog::FileMode QFileDialogArgs::mode
    self.uglySide.call('ritual_set_15QFileDialogArgs4mode', value.value)

  @options.SET
  def _setOptions(self, value: QFileDialog.Options) -> None:
    """
    Writes Qt's data member 'QFileDialog::Options QFileDialogArgs::options'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFileDialog.Options):
      raise TypeException('options', value, QFileDialog.Options)
    #  writes the data member QFileDialog::Options QFileDialogArgs::options
    self.uglySide.call('ritual_set_15QFileDialogArgs7options', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFileDialogArgs:
    """
    Gives a new QFileDialogArgs made by Qt's copy constructor: a C++
    QFileDialogArgs of its own, which Python owns, holding what this one
    holds.
    """
    return QFileDialogArgs(self)

  def __deepcopy__(self, memo: dict) -> QFileDialogArgs:
    """As '__copy__': C++ copies a QFileDialogArgs whole."""
    return QFileDialogArgs(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QFileDialogArgs) -> None:
    """
    Notes what was given, for Qt's 'QFileDialogArgs::QFileDialogArgs(const
    QFileDialogArgs &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfiledialogargs.html#QFileDialogArgs

    Parameters
    ----------

    other : QFileDialogArgs
      Passed on as a value: Qt reads the C++ QFileDialogArgs, which stays
      Python's own.
    """
    #  QFileDialogArgs::QFileDialogArgs(const QFileDialogArgs &other)
    self._noteCreation(QFileDialogArgs, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QFileDialogArgsC1ERKS_',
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
