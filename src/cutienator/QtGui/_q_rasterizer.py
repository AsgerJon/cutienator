"""
QRasterizer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrasterizer_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRasterizer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRasterizer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRasterizer: a plain Python object standing in front
  of one C++ QRasterizer.

  C++ hands a QRasterizer around as a copy, so every C++ QRasterizer behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRasterizer that has a ritual and that Python can
  call so far, 4 names in all: 'setAntialiased', 'setClipRect', 'initialize',
  'rasterizeLine'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QRasterizer that Python can read are attributes, 1 in
  all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRasterizer::~QRasterizer()': the destructor: Python removes its
    C++ QRasterizer by it, and has no other use for it.
  - Qt's 'writes the data member QRasterizerPrivate * QRasterizer::d': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QRasterizer is created at the first use, not by
    'QRasterizer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRasterizer back gives a copy the ritual made for
    Python, in a new cute QRasterizer.
  - Each name of Qt's QRasterizer that has no cute function yet, 'rasterize',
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
  __qt_class__ = 'QRasterizer'

  #  Qt's '~QRasterizer()'. Naming it makes this a value class: Python owns
  #  every C++ QRasterizer behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QRasterizerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRasterizer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QRasterizerPrivate * QRasterizer::d'.
    """
    #  reads the data member QRasterizerPrivate * QRasterizer::d
    return self.uglySide.call('ritual_get_11QRasterizer1d')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAntialiased(self, antialiased: bool) -> None:
    """
    Calls Qt's 'void QRasterizer::setAntialiased(bool antialiased)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#setAntialiased

    Parameters
    ----------

    antialiased : bool
      Passed on as it is.
    """
    #  void QRasterizer::setAntialiased(bool antialiased)
    self.uglySide.call(
        'ritual_ZN11QRasterizer14setAntialiasedEb', antialiased,
    )

  @overload(QRect)
  def setClipRect(self, clipRect: QRect) -> None:
    """
    Calls Qt's 'void QRasterizer::setClipRect(const QRect &clipRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#setClipRect

    Parameters
    ----------

    clipRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QRasterizer::setClipRect(const QRect &clipRect)
    self.uglySide.call(
        'ritual_ZN11QRasterizer11setClipRectERK5QRect',
        self._valueOf(clipRect),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRasterizer:
    """
    Gives a new QRasterizer made by Qt's copy constructor: a C++ QRasterizer
    of its own, which Python owns, holding what this one holds.
    """
    return QRasterizer(self)

  def __deepcopy__(self, memo: dict) -> QRasterizer:
    """As '__copy__': C++ copies a QRasterizer whole."""
    return QRasterizer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRasterizer::QRasterizer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#QRasterizer
    """
    #  QRasterizer::QRasterizer()
    self._noteCreation(QRasterizer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QRasterizerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRasterizer) -> None:
    """
    Notes what was given, for Qt's 'QRasterizer::QRasterizer(const
    QRasterizer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#QRasterizer

    Parameters
    ----------

    other : QRasterizer
      Passed on as a value: Qt reads the C++ QRasterizer, which stays
      Python's own.
    """
    #  QRasterizer::QRasterizer(const QRasterizer &other)
    self._noteCreation(QRasterizer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QRasterizerC1ERKS_', self._valueOf(other),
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

  @overload(int, object)
  @overload(NoneType, object)
  def initialize(self, blend: Optional[int], data: object) -> None:
    """
    Calls Qt's 'void QRasterizer::initialize(ProcessSpans blend, void
    *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#initialize

    Parameters
    ----------

    blend : Optional[int]
      The address of a 'void (*)(int, const QT_FT_Span *, void *)', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QRasterizer::initialize(ProcessSpans blend, void *data)
    data = self._memoryOf(data, None, True)
    self.uglySide.call(
        'ritual_ZN11QRasterizer10initializeEPFviPK11QT_FT_Span_PvES3_',
        blend, data[0],
    )

  @overload(QPointF, QPointF, float)
  @overload(QPointF, QPointF, float, bool)
  def rasterizeLine(
      self,
      a: QPointF,
      b: QPointF,
      width: float,
      squareCap: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QRasterizer::rasterizeLine(const QPointF &a, const
    QPointF &b, qreal width, bool squareCap)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterizer.html#rasterizeLine

    Parameters
    ----------

    a : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    b : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    width : float
      Passed on as it is.

    squareCap : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QRasterizer::rasterizeLine(const QPointF &a, const QPointF &b,
    #      qreal width, bool squareCap)
    self.uglySide.call(
        'ritual_ZN11QRasterizer13rasterizeLineERK7QPointFS2_db',
        self._valueOf(a, 'QPointF'), self._valueOf(b, 'QPointF'), width,
        squareCap,
    )

  @staticmethod
  def rasterize(*__, **_) -> Never:
    """
    - Qt's 'void QRasterizer::rasterize(const QT_FT_Outline *outline,
      Qt::FillRule fillRule)': Qt's library has no name for it, and its code
      in Qt's source does not compile apart from its file: no member named
      'begin' in 'QStringConverter'.
    - Qt's 'void QRasterizer::rasterize(const QPainterPath &path,
      Qt::FillRule fillRule)': Qt's library has no name for it, and its code
      in Qt's source does not compile apart from its file: no member named
      'begin' in 'QStringConverter'.
    """
    raise NotImplementedError(
        "'QRasterizer.rasterize' has no cute function yet. Qt's 'void "
        "QRasterizer::rasterize(const QT_FT_Outline *outline, Qt::FillRule "
        "fillRule)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'begin' in 'QStringConverter'. Qt's 'void "
        "QRasterizer::rasterize(const QPainterPath &path, Qt::FillRule "
        "fillRule)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no member named "
        "'begin' in 'QStringConverter'.")
