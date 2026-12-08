"""
QFontDialogOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontDialogOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontDialogOptions: a plain Python object standing in
  front of one C++ QFontDialogOptions.

  What exists
  -----------

  Every function of Qt's QFontDialogOptions that has a ritual and that Python
  can call so far, 8 names in all: 'create', 'clone', 'windowTitle',
  'setWindowTitle', 'setOption', 'testOption', 'setOptions', 'options'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QFontDialogOptions that Python can read are attributes, 1 in all: 'd'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontDialogOptions::~QFontDialogOptions()': the destructor: Python
    never removes a C++ QFontDialogOptions.
  - Qt's 'writes the data member QFontDialogOptionsPrivate *
    QFontDialogOptions::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  5 of the 15 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QFontDialogOptions is created at the first use, not by
    'QFontDialogOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFontDialogOptions.
  """

  #  The enums Qt writes inside QFontDialogOptions, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class FontDialogOption(CuteFlags):
    """
    The flags enum 'QFontDialogOptions::FontDialogOption' of Qt, with the 6
    names Qt gives in it. Qt names the type of its combinations
    'QFontDialogOptions::FontDialogOptions'.
    """

    NoButtons = 0x1
    DontUseNativeDialog = 0x2
    ScalableFonts = 0x4
    NonScalableFonts = 0x8
    MonospacedFonts = 0x10
    ProportionalFonts = 0x20

  FontDialogOptions = FontDialogOption

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def create() -> Optional[QFontDialogOptions]:
    """
    Calls Qt's 'QSharedPointer<QFontDialogOptions>
    QFontDialogOptions::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#create

    Returns
    -------

    Optional[QFontDialogOptions]
      The cute object the QSharedPointer<QFontDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QFontDialogOptions> QFontDialogOptions::create()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QFontDialogOptions6createEv',
    )
    return QFontDialogOptions._cuteShared(
        address,
        'QtGui',
        'QFontDialogOptions__qsp_QFontDialogOptions')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDialogOptions'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontDialogOptions, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QFontDialogOptionsPrivate *
    QFontDialogOptions::d'.
    """
    #  reads the data member QFontDialogOptionsPrivate *
    #      QFontDialogOptions::d
    return self.uglySide.call('ritual_get_18QFontDialogOptions1d')

  def clone(self) -> Optional[QFontDialogOptions]:
    """
    Calls Qt's 'QSharedPointer<QFontDialogOptions>
    QFontDialogOptions::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#clone

    Returns
    -------

    Optional[QFontDialogOptions]
      The cute object the QSharedPointer<QFontDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSharedPointer<QFontDialogOptions> QFontDialogOptions::clone() const
    address = self.uglySide.call('ritual_ZNK18QFontDialogOptions5cloneEv')
    return QFontDialogOptions._cuteShared(
        address,
        'QtGui',
        'QFontDialogOptions__qsp_QFontDialogOptions')

  def windowTitle(self) -> str:
    """
    Calls Qt's 'QString QFontDialogOptions::windowTitle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogoptions.html#windowTitle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontDialogOptions::windowTitle() const
    return self.uglySide.call(
        'ritual_ZNK18QFontDialogOptions11windowTitleEv',
    )

  @overload(FontDialogOption)
  def testOption(self, option: FontDialogOption) -> bool:
    """
    Calls Qt's 'bool QFontDialogOptions::testOption(FontDialogOption option)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#testOption

    Parameters
    ----------

    option : FontDialogOption
      Passed on as its number.
    """
    #  bool QFontDialogOptions::testOption(FontDialogOption option) const
    return self.uglySide.call(
        'ritual_ZNK18QFontDialogOptions10testOptionENS_16FontDialogOptionE',
        option.value,
    )

  def options(self) -> FontDialogOptions:
    """
    Calls Qt's 'FontDialogOptions QFontDialogOptions::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#options

    Returns
    -------

    FontDialogOptions
      The value standing for the combination Qt gave back.
    """
    #  FontDialogOptions QFontDialogOptions::options() const
    return QFontDialogOptions.FontDialogOptions(self.uglySide.call(
        'ritual_ZNK18QFontDialogOptions7optionsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setWindowTitle(self, title: str) -> None:
    """
    Calls Qt's 'void QFontDialogOptions::setWindowTitle(const QString &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogoptions.html#setWindowTitle

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFontDialogOptions::setWindowTitle(const QString &a0)
    self.uglySide.call(
        'ritual_ZN18QFontDialogOptions14setWindowTitleERK7QString', title,
    )

  @overload(FontDialogOption)
  @overload(FontDialogOption, bool)
  def setOption(self, option: FontDialogOption, on: bool = True) -> None:
    """
    Calls Qt's 'void QFontDialogOptions::setOption(FontDialogOption option,
    bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#setOption

    Parameters
    ----------

    option : FontDialogOption
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QFontDialogOptions::setOption(FontDialogOption option, bool on)
    self.uglySide.call(
        'ritual_ZN18QFontDialogOptions9setOptionENS_16FontDialogOptionEb',
        option.value, on,
    )

  @overload(FontDialogOptions)
  def setOptions(self, options: FontDialogOptions) -> None:
    """
    Calls Qt's 'void QFontDialogOptions::setOptions(FontDialogOptions
    options)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontdialogoptions.html#setOptions

    Parameters
    ----------

    options : FontDialogOptions
      Passed on as its number.
    """
    #  void QFontDialogOptions::setOptions(FontDialogOptions options)
    self.uglySide.call(
        'ritual_ZN18QFontDialogOptions10setOptionsE6QFlagsINS_16FontDialogO'
        'ptionEE',
        options.value,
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

  @overload(int)
  @overload(NoneType)
  def __init__(self, dd: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QFontDialogOptions::QFontDialogOptions(QFontDialogOptionsPrivate *dd)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogoptions.html#QFontDialogOptions

    Parameters
    ----------

    dd : Optional[int]
      The address of a 'QFontDialogOptionsPrivate', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  QFontDialogOptions::QFontDialogOptions(QFontDialogOptionsPrivate *dd)
    self._noteCreation(QFontDialogOptions, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QFontDialogOptionsC1EP25QFontDialogOptionsPrivate',
        dd,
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
