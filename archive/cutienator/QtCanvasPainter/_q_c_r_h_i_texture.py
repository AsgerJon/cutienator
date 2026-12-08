"""
QCRHITexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRHITexture to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QCanvasPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCRHITexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRHITexture: a plain Python object standing in front
  of one C++ QCRHITexture.

  C++ hands a QCRHITexture around as a copy, so every C++ QCRHITexture behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCRHITexture yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCRHITexture that Python can
  read are attributes, 6 in all: 'tex', 'id', 'width', 'height', 'flags',
  'own'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRHITexture::~QCRHITexture()': the destructor: Python removes its
    C++ QCRHITexture by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCRHITexture is created at the first use, not by
    'QCRHITexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCRHITexture back gives a copy the ritual made for
    Python, in a new cute QCRHITexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRHITexture'

  #  Qt's '~QCRHITexture()'. Naming it makes this a value class: Python owns
  #  every C++ QCRHITexture behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QCRHITextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRHITexture, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  tex = Field()
  id = Field()
  width = Field()
  height = Field()
  flags = Field()
  own = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tex.GET
  def _getTex(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QCRHITexture::tex'.
    """
    #  reads the data member QRhiTexture * QCRHITexture::tex
    address = self.uglySide.call('ritual_get_12QCRHITexture3tex')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QCRHITexture::id'.
    """
    #  reads the data member int QCRHITexture::id
    return self.uglySide.call('ritual_get_12QCRHITexture2id')

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QCRHITexture::width'.
    """
    #  reads the data member int QCRHITexture::width
    return self.uglySide.call('ritual_get_12QCRHITexture5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QCRHITexture::height'.
    """
    #  reads the data member int QCRHITexture::height
    return self.uglySide.call('ritual_get_12QCRHITexture6height')

  @flags.GET
  def _getFlags(self) -> QCanvasPainter.ImageFlags:
    """
    Reads Qt's data member 'QCanvasPainter::ImageFlags QCRHITexture::flags'.
    """
    #  reads the data member QCanvasPainter::ImageFlags QCRHITexture::flags
    return QCanvasPainter.ImageFlags(self.uglySide.call(
        'ritual_get_12QCRHITexture5flags',
    ))

  @own.GET
  def _getOwn(self) -> bool:
    """
    Reads Qt's data member 'bool QCRHITexture::own'.
    """
    #  reads the data member bool QCRHITexture::own
    return self.uglySide.call('ritual_get_12QCRHITexture3own')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tex.SET
  def _setTex(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QCRHITexture::tex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('tex', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QCRHITexture::tex
    self.uglySide.call(
        'ritual_set_12QCRHITexture3tex', self._addressOf(value),
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRHITexture::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QCRHITexture::id
    self.uglySide.call('ritual_set_12QCRHITexture2id', value)

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRHITexture::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QCRHITexture::width
    self.uglySide.call('ritual_set_12QCRHITexture5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRHITexture::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QCRHITexture::height
    self.uglySide.call('ritual_set_12QCRHITexture6height', value)

  @flags.SET
  def _setFlags(self, value: QCanvasPainter.ImageFlags) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::ImageFlags QCRHITexture::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.ImageFlags):
      raise TypeException('flags', value, QCanvasPainter.ImageFlags)
    #  writes the data member QCanvasPainter::ImageFlags QCRHITexture::flags
    self.uglySide.call('ritual_set_12QCRHITexture5flags', value.value)

  @own.SET
  def _setOwn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCRHITexture::own'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('own', value, bool)
    #  writes the data member bool QCRHITexture::own
    self.uglySide.call('ritual_set_12QCRHITexture3own', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCRHITexture:
    """
    Gives a new QCRHITexture made by Qt's copy constructor: a C++
    QCRHITexture of its own, which Python owns, holding what this one holds.
    """
    return QCRHITexture(self)

  def __deepcopy__(self, memo: dict) -> QCRHITexture:
    """As '__copy__': C++ copies a QCRHITexture whole."""
    return QCRHITexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCRHITexture::QCRHITexture()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcrhitexture.html#QCRHITexture
    """
    #  QCRHITexture::QCRHITexture()
    self._noteCreation(QCRHITexture, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN12QCRHITextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCRHITexture) -> None:
    """
    Notes what was given, for Qt's 'QCRHITexture::QCRHITexture(const
    QCRHITexture &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcrhitexture.html#QCRHITexture

    Parameters
    ----------

    other : QCRHITexture
      Passed on as a value: Qt reads the C++ QCRHITexture, which stays
      Python's own.
    """
    #  QCRHITexture::QCRHITexture(const QCRHITexture &other)
    self._noteCreation(QCRHITexture, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN12QCRHITextureC1ERKS_',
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
