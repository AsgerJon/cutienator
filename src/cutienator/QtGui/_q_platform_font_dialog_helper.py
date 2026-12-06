"""
QPlatformFontDialogHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QPlatformDialogHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QFont, QFontDialogOptions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QFontDialogOptions = WAIT['QFontDialogOptions']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformFontDialogHelper(QPlatformDialogHelper):
  """
  The cute side of Qt's QPlatformFontDialogHelper: a plain Python object
  standing in front of one C++ QPlatformFontDialogHelper.

  It is built on the cute 'QPlatformDialogHelper', as Qt's
  QPlatformFontDialogHelper is built on Qt's QPlatformDialogHelper, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformFontDialogHelper that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr',
  'setCurrentFont', 'currentFont', 'options', 'setOptions',
  'currentFontChanged', 'fontSelected'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QPlatformFontDialogHelper that Python can read are
  attributes, 1 in all: 'm_options'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformFontDialogHelper::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QPlatformFontDialogHelper::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'writes the data member QSharedPointer<QFontDialogOptions>
    QPlatformFontDialogHelper::m_options': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 13 functions Qt declares: 2 not a gap; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QPlatformFontDialogHelper is created at the first use, not by
    'QPlatformFontDialogHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformFontDialogHelper.
  - Qt tells when it has removed the C++ QPlatformFontDialogHelper. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPlatformFontDialogHelper that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QPlatformFontDialogHelper::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlatformFontDialogHelper::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN25QPlatformFontDialogHelper2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformFontDialogHelper'
  #  The signals Qt declares in QPlatformFontDialogHelper, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('currentFontChanged', 'fontSelected')

  #  The functions Qt calls itself that QPlatformFontDialogHelper is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setCurrentFont': (
          ('_ZN25QPlatformFontDialogHelper14setCurrentFontERK5QFont',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QFont'),
           )),
      ),
      'currentFont': (
          ('_ZNK25QPlatformFontDialogHelper11currentFontEv',
           ('address', 'value', 'QtGui:QFont'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformFontDialogHelper, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_options = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_options.GET
  def _getM_options(self) -> Optional[QFontDialogOptions]:
    """
    Reads Qt's data member 'QSharedPointer<QFontDialogOptions>
    QPlatformFontDialogHelper::m_options'.
    """
    #  reads the data member QSharedPointer<QFontDialogOptions>
    #      QPlatformFontDialogHelper::m_options
    address = self.uglySide.call(
        'ritual_get_25QPlatformFontDialogHelper9m_options',
    )
    from . import QFontDialogOptions
    return QFontDialogOptions._cuteShared(
        address,
        'QtGui',
        'QPlatformFontDialogHelper__qsp_QFontDialogOptions')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformFontDialogHelper::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformFontDialogHelper::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QPlatformFontDialogHelper10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def currentFont(self) -> QFont:
    """
    Qt's 'QFont QPlatformFontDialogHelper::currentFont() const', an abstract
    method: a class built on QPlatformFontDialogHelper writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#currentFont

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """

  def options(self) -> Optional[QFontDialogOptions]:
    """
    Calls Qt's 'const QSharedPointer<QFontDialogOptions>
    &QPlatformFontDialogHelper::options() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#options

    Returns
    -------

    Optional[QFontDialogOptions]
      The cute object the QSharedPointer<QFontDialogOptions> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  const QSharedPointer<QFontDialogOptions>
    #      &QPlatformFontDialogHelper::options() const
    address = self.uglySide.call(
        'ritual_ZNK25QPlatformFontDialogHelper7optionsEv',
    )
    from . import QFontDialogOptions
    return QFontDialogOptions._cuteShared(
        address,
        'QtGui',
        'QPlatformFontDialogHelper__qsp_QFontDialogOptions')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QFont)
  @abstract
  def setCurrentFont(self, a0: QFont) -> None:
    """
    Qt's 'void QPlatformFontDialogHelper::setCurrentFont(const QFont &a0)',
    an abstract method: a class built on QPlatformFontDialogHelper writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#setCurrentFont

    Parameters
    ----------

    a0 : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """

  @overload(QFontDialogOptions)
  @overload(NoneType)
  def setOptions(self, options: Optional[QFontDialogOptions]) -> None:
    """
    Calls Qt's 'void QPlatformFontDialogHelper::setOptions(const
    QSharedPointer<QFontDialogOptions> &options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#setOptions

    Parameters
    ----------

    options : Optional[QFontDialogOptions]
      Passed on as a QSharedPointer<QFontDialogOptions> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.
    """
    #  void QPlatformFontDialogHelper::setOptions(const
    #      QSharedPointer<QFontDialogOptions> &options)
    self.uglySide.call(
        'ritual_ZN25QPlatformFontDialogHelper10setOptionsERK14QSharedPointe'
        'rI18QFontDialogOptionsE',
        self._sharedOf(options, 'QtGui',
        'QPlatformFontDialogHelper__qsp_QFontDialogOptions'),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QPlatformFontDialogHelper::QPlatformFontDialogHelper()': the class
    is abstract, so C++ cannot make one, and the Cute++ class does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QPlatformFontDialogHelper.__init__' has no cute function yet. "
        "Qt's 'QPlatformFontDialogHelper::QPlatformFontDialogHelper()': the "
        "class is abstract, so C++ cannot make one, and the Cute++ class "
        "does not fill in every function it leaves open.")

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

  @overload(QFont)
  def currentFontChanged(self, font: QFont) -> None:
    """
    Calls Qt's 'void QPlatformFontDialogHelper::currentFontChanged(const
    QFont &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#currentFontChanged

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QPlatformFontDialogHelper::currentFontChanged(const QFont &font)
    self.uglySide.call(
        'ritual_ZN25QPlatformFontDialogHelper18currentFontChangedERK5QFont',
        self._valueOf(font),
    )

  @overload(QFont)
  def fontSelected(self, font: QFont) -> None:
    """
    Calls Qt's 'void QPlatformFontDialogHelper::fontSelected(const QFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformfontdialoghelper.html#fontSelected

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QPlatformFontDialogHelper::fontSelected(const QFont &font)
    self.uglySide.call(
        'ritual_ZN25QPlatformFontDialogHelper12fontSelectedERK5QFont',
        self._valueOf(font),
    )
