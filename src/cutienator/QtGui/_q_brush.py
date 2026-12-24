"""
QBrush binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qbrush.h,
#  Qt 6.12.0. Changes made here are lost, save 'data_ptr', '__doc__', written
#  by hand on 2026-12-12, and '__eq__', '__ne__', written by hand on
#  2026-12-13, and '__init__', 'setStyle', written by hand on 2026-12-23, and
#  'gradient', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QColor, QGradient, QImage, QPixmap, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QGradient = WAIT['QGradient']
  QImage = WAIT['QImage']
  QPixmap = WAIT['QPixmap']
  QTransform = WAIT['QTransform']


class QBrush(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBrush: a plain Python object standing in front of
  one C++ QBrush.

  C++ hands a QBrush around as a copy, so every C++ QBrush behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBrush that has a ritual and that Python can call so
  far, 16 names in all: 'swap', 'style', 'setStyle', 'transform',
  'setTransform', 'texture', 'setTexture', 'textureImage', 'setTextureImage',
  'color', 'setColor', 'gradient', 'isOpaque', '__eq__', '__ne__',
  'isDetached'. It can be made from Python, in 10 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBrush::~QBrush()': the destructor: Python removes its C++ QBrush
    by it, and has no other use for it.
  - Qt's 'QBrush &QBrush::operator=(const QBrush &brush)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QBrush &QBrush::operator=(QBrush &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QBrush &QBrush::operator=(Qt::BrushStyle style)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QBrush &QBrush::operator=(QColor color)': assignment: Python binds
    a name and has no operator for it.
  - Qt's 'QBrush &QBrush::operator=(Qt::GlobalColor color)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QVariant QBrush::operator QVariant() const': an operator Python has
    no name for.
  - Qt's 'bool operator==(const QColor &lhs, const QBrush &rhs)': takes in
    Python what 'bool operator==(const QBrush &lhs, const QColor &rhs)'
    takes.
  - Qt's 'bool operator!=(const QColor &lhs, const QBrush &rhs)': takes in
    Python what 'bool operator!=(const QBrush &lhs, const QColor &rhs)'
    takes.
  - Qt's 'bool operator==(const Qt::GlobalColor &lhs, const QBrush &rhs)',
    'bool operator!=(const Qt::GlobalColor &lhs, const QBrush &rhs)', 'bool
    operator==(const Qt::BrushStyle &lhs, const QBrush &rhs)' and 'bool
    operator!=(const Qt::BrushStyle &lhs, const QBrush &rhs)', the member on
    the left: Python asks the member first, which has Python ask the QBrush,
    so 'member == brush' calls what 'brush == member' calls; see '__eq__'.
  - Qt's 'DataPtr &QBrush::data_ptr()', which Qt marks internal: gives
    the brush's own 'std::unique_ptr<QBrushData,
    QBrushDataPointerDeleter>', the inside of the class, which the ledger's
    ruling (b) on Qt's pointers to their own data leaves to C++; see
    'data_ptr'.

  What has no ritual
  ------------------

  4 of the 51 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QBrush is created at the first use, not by 'QBrush(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBrush back gives a copy the ritual made for Python,
    in a new cute QBrush.
  - Each name of Qt's QBrush that has no cute function yet, 'data_ptr', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  - 'brush == member' and 'brush != member', with a member of Qt.GlobalColor
    or of Qt.BrushStyle, are written by hand: Qt takes the member by
    reference; see '__eq__'. As in C++, a brush equals a style where it is
    as 'QBrush(style)' is, black included, and a colour where it is as
    'QBrush(colour)' is.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBrush'

  #  What C++ makes a QBrush of, unasked, where a QBrush is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QBrush is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = (
      'Qt.BrushStyle', 'QColor', 'Qt.GlobalColor', 'QPixmap', 'QImage',
      'QGradient',
  )

  #  Qt's '~QBrush()'. Naming it makes this a value class: Python owns every
  #  C++ QBrush behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QBrushD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def style(self) -> Qt.BrushStyle:
    """
    Calls Qt's 'Qt::BrushStyle QBrush::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#style

    Returns
    -------

    Qt.BrushStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.BrushStyle(number)'
      gives.
    """
    #  Qt::BrushStyle QBrush::style() const
    return Qt.BrushStyle(self.uglySide.call('ritual_ZNK6QBrush5styleEv'))

  def transform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QBrush::transform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#transform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QBrush::transform() const
    address = self.uglySide.call('ritual_ZNK6QBrush9transformEv')
    from . import QTransform
    return QTransform._cuteOwning(address)

  def texture(self) -> QPixmap:
    """
    Calls Qt's 'QPixmap QBrush::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#texture

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QBrush::texture() const
    address = self.uglySide.call('ritual_ZNK6QBrush7textureEv')
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  def textureImage(self) -> QImage:
    """
    Calls Qt's 'QImage QBrush::textureImage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#textureImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QBrush::textureImage() const
    address = self.uglySide.call('ritual_ZNK6QBrush12textureImageEv')
    from . import QImage
    return QImage._cuteOwning(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'const QColor &QBrush::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  const QColor &QBrush::color() const
    address = self.uglySide.call('ritual_ZNK6QBrush5colorEv')
    from . import QColor
    return QColor._cuteOwning(address)

  def gradient(self) -> Optional[QGradient]:
    """
    Calls Qt's 'const QGradient *QBrush::gradient() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#gradient

    Returns
    -------

    Optional[QGradient]
      A copy that Python owns, as a QLinearGradient, a QRadialGradient or a
      QConicalGradient. None when Qt gave back no object. Qt gives the
      address of the one inside of the brush, which was read once the brush
      was gone, or had another. By hand on 2026-12-24 (the ledger's P282).
    """
    #  const QGradient *QBrush::gradient() const
    address = self.uglySide.call('ritual_ZNK6QBrush8gradientEv')
    from . import QGradient
    inside = QGradient._cuteAt(address)
    return None if inside is None else inside.__copy__()

  def isOpaque(self) -> bool:
    """
    Calls Qt's 'bool QBrush::isOpaque() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#isOpaque
    """
    #  bool QBrush::isOpaque() const
    return self.uglySide.call('ritual_ZNK6QBrush8isOpaqueEv')

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QBrush::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#isDetached
    """
    #  bool QBrush::isDetached() const
    return self.uglySide.call('ritual_ZNK6QBrush10isDetachedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.BrushStyle)
  def setStyle(self, style: Qt.BrushStyle) -> None:
    """
    Calls Qt's 'void QBrush::setStyle(Qt::BrushStyle a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setStyle

    Parameters
    ----------

    style : Qt.BrushStyle
      Passed on as its number.
    """
    #  void QBrush::setStyle(Qt::BrushStyle a0)
    CuteMixin._refuseNameless(style)
    self.uglySide.call(
        'ritual_ZN6QBrush8setStyleEN2Qt10BrushStyleE', style.value,
    )

  @overload(QTransform)
  def setTransform(self, matrix: QTransform) -> None:
    """
    Calls Qt's 'void QBrush::setTransform(const QTransform &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setTransform

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QBrush::setTransform(const QTransform &a0)
    self.uglySide.call(
        'ritual_ZN6QBrush12setTransformERK10QTransform',
        self._valueOf(matrix),
    )

  @overload(QPixmap)
  def setTexture(self, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'void QBrush::setTexture(const QPixmap &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setTexture

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  void QBrush::setTexture(const QPixmap &pixmap)
    self.uglySide.call(
        'ritual_ZN6QBrush10setTextureERK7QPixmap', self._valueOf(pixmap),
    )

  @overload(QImage)
  def setTextureImage(self, image: QImage) -> None:
    """
    Calls Qt's 'void QBrush::setTextureImage(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setTextureImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QBrush::setTextureImage(const QImage &image)
    self.uglySide.call(
        'ritual_ZN6QBrush15setTextureImageERK6QImage', self._valueOf(image),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QBrush::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QBrush::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN6QBrush8setColorERK6QColor', self._valueOf(color),
    )

  @overload(Qt.GlobalColor)
  def setColor(self, color: Qt.GlobalColor) -> None:
    """
    Calls Qt's 'void QBrush::setColor(Qt::GlobalColor color)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#setColor

    Parameters
    ----------

    color : Qt.GlobalColor
      Passed on as its number.
    """
    #  void QBrush::setColor(Qt::GlobalColor color)
    self.uglySide.call(
        'ritual_ZN6QBrush8setColorEN2Qt11GlobalColorE', color.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBrush:
    """
    Gives a new QBrush made by Qt's copy constructor: a C++ QBrush of its
    own, which Python owns, holding what this one holds.
    """
    return QBrush(self)

  def __deepcopy__(self, memo: dict) -> QBrush:
    """As '__copy__': C++ copies a QBrush whole."""
    return QBrush(self)

  @overload(THIS)
  def __eq__(self, b: QBrush) -> bool:
    """
    Calls Qt's 'bool QBrush::operator==(const QBrush &b) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator==

    Parameters
    ----------

    b : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  bool QBrush::operator==(const QBrush &b) const
    return self.uglySide.call('ritual_ZNK6QBrusheqERKS_', self._valueOf(b))

  @overload(QColor)
  def __eq__(self, rhs: QColor) -> bool:
    """
    Calls Qt's 'bool operator==(const QBrush &lhs, const QColor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator==

    Parameters
    ----------

    rhs : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool operator==(const QBrush &lhs, const QColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK6QBrushRK6QColor',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(Qt.GlobalColor)
  def __eq__(self, rhs: Qt.GlobalColor) -> bool:
    """
    Calls Qt's 'bool operator==(const QBrush &lhs, const Qt::GlobalColor
    &rhs)'. Written by hand on 2026-12-13 (the ledger's P72): Qt takes the
    member by reference, and the ritual RitualGenerator writes takes it by
    its address, 'const Qt::GlobalColor *'. It is called here with the
    address of a number of C holding the number of the member: C++ keeps a
    Qt::GlobalColor, an enum with no type of its own named, in a number of
    four bytes on every system, here a C 'int'.

    'x == member' asks this function, and so does 'member == x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator==

    Parameters
    ----------

    rhs : Qt.GlobalColor
      A member of Qt.GlobalColor, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator==(const QBrush &lhs, const Qt::GlobalColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK6QBrushRKN2Qt11GlobalColorE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload(Qt.BrushStyle)
  def __eq__(self, rhs: Qt.BrushStyle) -> bool:
    """
    Calls Qt's 'bool operator==(const QBrush &lhs, const Qt::BrushStyle
    &rhs)'. Written by hand on 2026-12-13 (the ledger's P72): Qt takes the
    member by reference, and the ritual RitualGenerator writes takes it by
    its address, 'const Qt::BrushStyle *'. It is called here with the address
    of a number of C holding the number of the member: C++ keeps a
    Qt::BrushStyle, an enum with no type of its own named, in a number of
    four bytes on every system, here a C 'int'.

    'x == member' asks this function, and so does 'member == x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator==

    Parameters
    ----------

    rhs : Qt.BrushStyle
      A member of Qt.BrushStyle, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator==(const QBrush &lhs, const Qt::BrushStyle &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK6QBrushRKN2Qt10BrushStyleE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, b: QBrush) -> bool:
    """
    Calls Qt's 'bool QBrush::operator!=(const QBrush &b) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator!=

    Parameters
    ----------

    b : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  bool QBrush::operator!=(const QBrush &b) const
    return self.uglySide.call('ritual_ZNK6QBrushneERKS_', self._valueOf(b))

  @overload(QColor)
  def __ne__(self, rhs: QColor) -> bool:
    """
    Calls Qt's 'bool operator!=(const QBrush &lhs, const QColor &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator!=

    Parameters
    ----------

    rhs : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  bool operator!=(const QBrush &lhs, const QColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK6QBrushRK6QColor',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(Qt.GlobalColor)
  def __ne__(self, rhs: Qt.GlobalColor) -> bool:
    """
    Calls Qt's 'bool operator!=(const QBrush &lhs, const Qt::GlobalColor
    &rhs)'. Written by hand on 2026-12-13 (the ledger's P72): Qt takes the
    member by reference, and the ritual RitualGenerator writes takes it by
    its address, 'const Qt::GlobalColor *'. It is called here with the
    address of a number of C holding the number of the member: C++ keeps a
    Qt::GlobalColor, an enum with no type of its own named, in a number of
    four bytes on every system, here a C 'int'.

    'x != member' asks this function, and so does 'member != x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator!=

    Parameters
    ----------

    rhs : Qt.GlobalColor
      A member of Qt.GlobalColor, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator!=(const QBrush &lhs, const Qt::GlobalColor &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK6QBrushRKN2Qt11GlobalColorE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload(Qt.BrushStyle)
  def __ne__(self, rhs: Qt.BrushStyle) -> bool:
    """
    Calls Qt's 'bool operator!=(const QBrush &lhs, const Qt::BrushStyle
    &rhs)'. Written by hand on 2026-12-13 (the ledger's P72): Qt takes the
    member by reference, and the ritual RitualGenerator writes takes it by
    its address, 'const Qt::BrushStyle *'. It is called here with the address
    of a number of C holding the number of the member: C++ keeps a
    Qt::BrushStyle, an enum with no type of its own named, in a number of
    four bytes on every system, here a C 'int'.

    'x != member' asks this function, and so does 'member != x': Python
    asks the member first, which has Python ask the cute object; see
    'CuteNum.__eq__'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#operator!=

    Parameters
    ----------

    rhs : Qt.BrushStyle
      A member of Qt.BrushStyle, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(rhs.value)
    #  bool operator!=(const QBrush &lhs, const Qt::BrushStyle &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK6QBrushRKN2Qt10BrushStyleE',
        CuteMixin._valueOf(self), ctypes.addressof(number),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QBrush::QBrush()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush
    """
    #  QBrush::QBrush()
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1Ev',
    ))

  @overload(Qt.BrushStyle)
  def __init__(self, bs: Qt.BrushStyle) -> None:
    """
    Notes what was given, for Qt's 'QBrush::QBrush(Qt::BrushStyle bs)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    bs : Qt.BrushStyle
      Passed on as its number.
    """
    #  QBrush::QBrush(Qt::BrushStyle bs)
    CuteMixin._refuseNameless(bs)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1EN2Qt10BrushStyleE', bs.value,
    ))

  @overload(QColor)
  @overload(QColor, Qt.BrushStyle)
  def __init__(
      self,
      color: QColor,
      bs: Qt.BrushStyle = Qt.BrushStyle.SolidPattern,
  ) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QColor &color, Qt::BrushStyle bs)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    bs : Qt.BrushStyle
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.BrushStyle.SolidPattern.
    """
    #  QBrush::QBrush(const QColor &color, Qt::BrushStyle bs)
    CuteMixin._refuseNameless(bs)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERK6QColorN2Qt10BrushStyleE',
        self._valueOf(color), bs.value,
    ))
    self._getUglySide()

  @overload(Qt.GlobalColor)
  @overload(Qt.GlobalColor, Qt.BrushStyle)
  def __init__(
      self,
      color: Qt.GlobalColor,
      bs: Qt.BrushStyle = Qt.BrushStyle.SolidPattern,
  ) -> None:
    """
    Notes what was given, for Qt's 'QBrush::QBrush(Qt::GlobalColor color,
    Qt::BrushStyle bs)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    color : Qt.GlobalColor
      Passed on as its number.

    bs : Qt.BrushStyle
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.BrushStyle.SolidPattern.
    """
    #  QBrush::QBrush(Qt::GlobalColor color, Qt::BrushStyle bs)
    CuteMixin._refuseNameless(bs)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1EN2Qt11GlobalColorENS0_10BrushStyleE',
        color.value, bs.value,
    ))

  @overload(QColor, QPixmap)
  def __init__(self, color: QColor, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QColor &color, const QPixmap &pixmap)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  QBrush::QBrush(const QColor &color, const QPixmap &pixmap)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERK6QColorRK7QPixmap',
        self._valueOf(color), self._valueOf(pixmap),
    ))
    self._getUglySide()

  @overload(Qt.GlobalColor, QPixmap)
  def __init__(self, color: Qt.GlobalColor, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'QBrush::QBrush(Qt::GlobalColor color, const QPixmap &pixmap)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    color : Qt.GlobalColor
      Passed on as its number.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  QBrush::QBrush(Qt::GlobalColor color, const QPixmap &pixmap)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1EN2Qt11GlobalColorERK7QPixmap',
        color.value, self._valueOf(pixmap),
    ))
    self._getUglySide()

  @overload(QPixmap)
  def __init__(self, pixmap: QPixmap) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QPixmap &pixmap)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  QBrush::QBrush(const QPixmap &pixmap)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERK7QPixmap', self._valueOf(pixmap),
    ))
    self._getUglySide()

  @overload(QImage)
  def __init__(self, image: QImage) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QImage &image)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  QBrush::QBrush(const QImage &image)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERK6QImage', self._valueOf(image),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, brush: QBrush) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QBrush &brush)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  QBrush::QBrush(const QBrush &brush)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERKS_', self._valueOf(brush),
    ))
    self._getUglySide()

  @overload(QGradient)
  def __init__(self, gradient: QGradient) -> None:
    """
    Calls Qt's 'QBrush::QBrush(const QGradient &gradient)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#QBrush

    Parameters
    ----------

    gradient : QGradient
      Passed on as a value: Qt reads the C++ QGradient, which stays Python's
      own.
    """
    #  QBrush::QBrush(const QGradient &gradient)
    self._noteCreation(QBrush, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QBrushC1ERK9QGradient', self._valueOf(gradient),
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
  def swap(self, other: QBrush) -> None:
    """
    Calls Qt's 'void QBrush::swap(QBrush &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbrush.html#swap

    Parameters
    ----------

    other : QBrush
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QBrush::swap(QBrush &other)
    self.uglySide.call('ritual_ZN6QBrush4swapERS_', self._valueOf(other))

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QBrush::data_ptr()': Qt marks it internal; it gives the
    brush's own 'std::unique_ptr<QBrushData, QBrushDataPointerDeleter>',
    the inside of the class. QBrushData is declared in Qt's public header
    'qbrush.h', but a change made through it skips what QBrush does around
    its data: Qt removes the data by the destructor its 'style' names, so
    a new 'style' has Qt remove it as another struct, and the data of a
    default QBrush is the one every default brush shares. What C++ reads
    it for, Python has by Qt's public functions: 'isDetached()' tells of
    the sharing of the data, and 'style()', 'color()', 'transform()',
    'texture()' and 'gradient()' read every value the data holds. So it
    stays a stub, as the ledger's ruling (b) on Qt's pointers to their
    own data has it. The road: the cute QBrushData itself, read by a hand
    ritual calling 'get()' of the pointer and holding a copy of the brush
    that shares the data, which keeps it alive, as written on 2026-12-12
    and taken back for ruling (b); it waits for a ruling that lets it in.
    """
    raise NotImplementedError(
        "'QBrush.data_ptr' has no cute function. Qt's 'DataPtr "
        "&QBrush::data_ptr()', which Qt marks internal: gives the brush's "
        "own 'std::unique_ptr<QBrushData, QBrushDataPointerDeleter>', the "
        "inside of the class. QBrushData is declared in Qt's public header "
        "'qbrush.h', but a change made through it skips what QBrush does "
        "around its data: Qt removes the data by the destructor its "
        "'style' names, so a new 'style' has Qt remove it as another "
        "struct, and the data of a default QBrush is the one every default "
        "brush shares. What C++ reads it for, Python has by Qt's public "
        "functions: 'isDetached()' tells of the sharing of the data, and "
        "'style()', 'color()', 'transform()', 'texture()' and 'gradient()' "
        "read every value the data holds. So it stays a stub, as the "
        "ledger's ruling (b) on Qt's pointers to their own data has it. The "
        "road: the cute QBrushData itself, read by a hand ritual calling "
        "'get()' of the pointer and holding a copy of the brush that shares "
        "the data, which keeps it alive, as written on 2026-12-12 and taken "
        "back for ruling (b); it waits for a ruling that lets it in.")
