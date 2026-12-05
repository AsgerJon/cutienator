"""
QAbstractFileIconProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qabstractfileiconprovider.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QFileInfo
  from . import QAbstractFileIconProviderPrivate, QIcon
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileIconProviderPrivate = WAIT['QAbstractFileIconProviderPrivate']
  QFileInfo = WAIT['QFileInfo']


class QAbstractFileIconProvider(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractFileIconProvider: a plain Python object
  standing in front of one C++ QAbstractFileIconProvider.

  What exists
  -----------

  Every function of Qt's QAbstractFileIconProvider that has a ritual and that
  Python can call so far, 5 names in all: 'icon', 'type', 'setOptions',
  'options', 'd_func'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractFileIconProvider::~QAbstractFileIconProvider()': the
    destructor: Python never removes a C++ QAbstractFileIconProvider.
  - Qt's 'const QAbstractFileIconProviderPrivate
    *QAbstractFileIconProvider::d_func() const': takes in Python what
    'QAbstractFileIconProviderPrivate *QAbstractFileIconProvider::d_func()'
    takes.

  What has no ritual
  ------------------

  5 of the 15 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractFileIconProvider is created at the first use, not by
    'QAbstractFileIconProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractFileIconProvider.
  """

  #  The enums Qt writes inside QAbstractFileIconProvider, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class IconType(CuteNum):
    """
    The enum 'QAbstractFileIconProvider::IconType' of Qt, with the 7 names Qt
    gives in it.
    """

    Computer = Kee[int](0)
    Desktop = Kee[int](1)
    Trashcan = Kee[int](2)
    Network = Kee[int](3)
    Drive = Kee[int](4)
    Folder = Kee[int](5)
    File = Kee[int](6)

  class Option(CuteFlags):
    """
    The flags enum 'QAbstractFileIconProvider::Option' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QAbstractFileIconProvider::Options'.
    """

    DontUseCustomDirectoryIcons = 0x1

  Options = Option

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractFileIconProvider'

  #  What C++ makes a QAbstractFileIconProvider of, unasked, where a
  #  QAbstractFileIconProvider is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QAbstractFileIconProvider is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstractFileIconProviderPrivate',)

  #  A C++ QAbstractFileIconProvider Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractFileIconProvider'

  #  The functions Qt calls itself that QAbstractFileIconProvider is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'icon': (
          ('_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE',
           ('address', 'value', 'QtGui:QIcon'),
           (
               ('int', 'enum', 'QtGui:QAbstractFileIconProvider.IconType'),
           )),
          ('_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo',
           ('address', 'value', 'QtGui:QIcon'),
           (
               ('address', 'value', 'QtCore:QFileInfo'),
           )),
      ),
      'type': (
          ('_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo',
           ('address', 'text', ''),
           (
               ('address', 'value', 'QtCore:QFileInfo'),
           )),
      ),
      'setOptions': (
          ('_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_6OptionEE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'flags', 'QtGui:QAbstractFileIconProvider.Option'),
           )),
      ),
      'options': (
          ('_ZNK25QAbstractFileIconProvider7optionsEv',
           ('int', 'flags', 'QtGui:QAbstractFileIconProvider.Option'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(IconType)
  def icon(self, a0: IconType) -> QIcon:
    """
    Calls Qt's 'QIcon QAbstractFileIconProvider::icon(IconType a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#icon

    Parameters
    ----------

    a0 : IconType
      Passed on as its number.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QAbstractFileIconProvider::icon(IconType a0) const
    ritual = 'ritual_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAbstractFileIconProvider4iconENS_8IconTypeE'
    address = self.uglySide.call(ritual, a0.value)
    from . import QIcon
    return QIcon._cuteOwning(address)

  @overload(QFileInfo)
  def icon(self, a0: QFileInfo) -> QIcon:
    """
    Calls Qt's 'QIcon QAbstractFileIconProvider::icon(const QFileInfo &a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#icon

    Parameters
    ----------

    a0 : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QAbstractFileIconProvider::icon(const QFileInfo &a0) const
    ritual = 'ritual_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAbstractFileIconProvider4iconERK9QFileInfo'
    address = self.uglySide.call(ritual, self._valueOf(a0))
    from . import QIcon
    return QIcon._cuteOwning(address)

  @overload(QFileInfo)
  def type(self, info: QFileInfo) -> str:
    """
    Calls Qt's 'QString QAbstractFileIconProvider::type(const QFileInfo &a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#type

    Parameters
    ----------

    info : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
    ritual = 'ritual_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAbstractFileIconProvider4typeERK9QFileInfo'
    return self.uglySide.call(ritual, self._valueOf(info))

  def options(self) -> Options:
    """
    Calls Qt's 'Options QAbstractFileIconProvider::options() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#options

    Returns
    -------

    Options
      The value standing for the combination Qt gave back.
    """
    #  Options QAbstractFileIconProvider::options() const
    ritual = 'ritual_ZNK25QAbstractFileIconProvider7optionsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QAbstractFileIconProvider7optionsEv'
    return QAbstractFileIconProvider.Options(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Options)
  def setOptions(self, options: Options) -> None:
    """
    Calls Qt's 'void QAbstractFileIconProvider::setOptions(Options a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#setOptions

    Parameters
    ----------

    options : Options
      Passed on as its number.
    """
    #  void QAbstractFileIconProvider::setOptions(Options a0)
    ritual = (
        'ritual_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_6Optio'
        'nEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QAbstractFileIconProvider10setOptionsE6QFlagsINS_'
          '6OptionEE')
    self.uglySide.call(ritual, options.value)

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
    'QAbstractFileIconProvider::QAbstractFileIconProvider()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html
    """
    #  QAbstractFileIconProvider::QAbstractFileIconProvider()
    self._noteCreation(QAbstractFileIconProvider, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QAbstractFileIconProviderC1Ev',
    ))

  @overload(QAbstractFileIconProviderPrivate)
  def __init__(self, dd: QAbstractFileIconProviderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractFileIconProvider::QAbstractFileIconProvider(
    QAbstractFileIconProviderPrivate &dd)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html

    Parameters
    ----------

    dd : QAbstractFileIconProviderPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QAbstractFileIconProvider::QAbstractFileIconProvider(
    #      QAbstractFileIconProviderPrivate &dd)
    self._noteCreation(QAbstractFileIconProvider, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN25QAbstractFileIconProviderC1ER32QAbstractFileIconProvide'
        'rPrivate',
        self._addressOf(dd),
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

  def d_func(self) -> Optional[QAbstractFileIconProviderPrivate]:
    """
    Calls Qt's 'QAbstractFileIconProviderPrivate
    *QAbstractFileIconProvider::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractfileiconprovider.html#d_func

    Returns
    -------

    Optional[QAbstractFileIconProviderPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractFileIconProviderPrivate *QAbstractFileIconProvider::d_func()
    address = self.uglySide.call(
        'ritual_ZN25QAbstractFileIconProvider6d_funcEv',
    )
    from . import QAbstractFileIconProviderPrivate
    return QAbstractFileIconProviderPrivate._cuteAt(address)
