"""
QPdfPage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdfPage to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QPdf

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QPdfPage(QPdf.ByteStream):
  """
  The cute side of Qt's QPdfPage: a plain Python object standing in front of
  one C++ QPdfPage.

  It is built on the cute 'QPdf::ByteStream', as Qt's QPdfPage is built on
  Qt's QPdf::ByteStream, and has everything that class has.

  C++ hands a QPdfPage around as a copy, so every C++ QPdfPage behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPdfPage yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QPdfPage that Python can read are
  attributes, 6 in all: 'images', 'graphicStates', 'patterns', 'fonts',
  'annotations', 'pageSize'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPdfPage::~QPdfPage()': the destructor: Python removes its C++
    QPdfPage by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 leans on 'QPdf.

  What to expect
  --------------

  - The C++ QPdfPage is created at the first use, not by 'QPdfPage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPdfPage back gives a copy the ritual made for
    Python, in a new cute QPdfPage.
  - Each name of Qt's QPdfPage that has no cute function yet, 'streamImage',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfPage'

  #  Qt's '~QPdfPage()'. Naming it makes this a value class: Python owns
  #  every C++ QPdfPage behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QPdfPageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfPage, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  images = Field()
  graphicStates = Field()
  patterns = Field()
  fonts = Field()
  annotations = Field()
  pageSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @images.GET
  def _getImages(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfPage::images' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QPdfPage::images
    address = self.uglySide.call('ritual_get_8QPdfPage6images')
    return QList['quint32']._cuteInside(address, self)

  @graphicStates.GET
  def _getGraphicStates(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfPage::graphicStates' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QPdfPage::graphicStates
    address = self.uglySide.call('ritual_get_8QPdfPage13graphicStates')
    return QList['quint32']._cuteInside(address, self)

  @patterns.GET
  def _getPatterns(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfPage::patterns' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QPdfPage::patterns
    address = self.uglySide.call('ritual_get_8QPdfPage8patterns')
    return QList['quint32']._cuteInside(address, self)

  @fonts.GET
  def _getFonts(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfPage::fonts' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QPdfPage::fonts
    address = self.uglySide.call('ritual_get_8QPdfPage5fonts')
    return QList['quint32']._cuteInside(address, self)

  @annotations.GET
  def _getAnnotations(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<uint> QPdfPage::annotations' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QList<uint> QPdfPage::annotations
    address = self.uglySide.call('ritual_get_8QPdfPage11annotations')
    return QList['quint32']._cuteInside(address, self)

  @pageSize.GET
  def _getPageSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QPdfPage::pageSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPdfPage. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QPdfPage::pageSize
    address = self.uglySide.call('ritual_get_8QPdfPage8pageSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @images.SET
  def _setImages(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfPage::images'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('images', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfPage::images
    self.uglySide.call('ritual_set_8QPdfPage6images', self._valueOf(value))

  @graphicStates.SET
  def _setGraphicStates(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfPage::graphicStates'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('graphicStates', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfPage::graphicStates
    self.uglySide.call(
        'ritual_set_8QPdfPage13graphicStates', self._valueOf(value),
    )

  @patterns.SET
  def _setPatterns(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfPage::patterns'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('patterns', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfPage::patterns
    self.uglySide.call('ritual_set_8QPdfPage8patterns', self._valueOf(value))

  @fonts.SET
  def _setFonts(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfPage::fonts'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('fonts', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfPage::fonts
    self.uglySide.call('ritual_set_8QPdfPage5fonts', self._valueOf(value))

  @annotations.SET
  def _setAnnotations(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<uint> QPdfPage::annotations'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('annotations', value, QList['quint32'])
    #  writes the data member QList<uint> QPdfPage::annotations
    self.uglySide.call(
        'ritual_set_8QPdfPage11annotations', self._valueOf(value),
    )

  @pageSize.SET
  def _setPageSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QPdfPage::pageSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pageSize', value, QSize)
    #  writes the data member QSize QPdfPage::pageSize
    self.uglySide.call('ritual_set_8QPdfPage8pageSize', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPdfPage:
    """
    Gives a new QPdfPage made by Qt's copy constructor: a C++ QPdfPage of its
    own, which Python owns, holding what this one holds.
    """
    return QPdfPage(self)

  def __deepcopy__(self, memo: dict) -> QPdfPage:
    """As '__copy__': C++ copies a QPdfPage whole."""
    return QPdfPage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPdfPage::QPdfPage()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdfpage.html#QPdfPage
    """
    #  QPdfPage::QPdfPage()
    self._noteCreation(QPdfPage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPdfPageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPdfPage) -> None:
    """
    Notes what was given, for Qt's 'QPdfPage::QPdfPage(const QPdfPage
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdfpage.html#QPdfPage

    Parameters
    ----------

    other : QPdfPage
      Passed on as a value: Qt reads the C++ QPdfPage, which stays Python's
      own.
    """
    #  QPdfPage::QPdfPage(const QPdfPage &other)
    self._noteCreation(QPdfPage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QPdfPageC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def streamImage(*__, **_) -> Never:
    """
    Qt's 'void QPdfPage::streamImage(int w, int h, uint object)': leans on
    'QPdf::ByteStream::operator<<(char const*)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QPdfPage.streamImage' has no cute function yet. Qt's 'void "
        "QPdfPage::streamImage(int w, int h, uint object)': leans on "
        "'QPdf::ByteStream::operator<<(char const*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
