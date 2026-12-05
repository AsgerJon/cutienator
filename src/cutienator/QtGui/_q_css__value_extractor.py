"""
QCss::ValueExtractor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::ValueExtractor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QCss

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QSize, QString
  from . import QBrush, QFont, QIcon, QPalette, QTextLength
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QFont = WAIT['QFont']
  QIcon = WAIT['QIcon']
  QPalette = WAIT['QPalette']
  QSize = WAIT['QSize']
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ValueExtractor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::ValueExtractor: a plain Python object standing
  in front of one C++ QCss::ValueExtractor.

  C++ hands a QCss::ValueExtractor around as a copy, so every C++
  QCss::ValueExtractor behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::ValueExtractor that has a ritual and that
  Python can call so far, 17 names in all: 'extractFont',
  'extractBackground', 'extractGeometry', 'extractPosition', 'extractBox',
  'extractBorder', 'extractOutline', 'extractPalette',
  'extractStyleFeatures', 'extractImage', 'extractIcon', 'lengthValues',
  'textLength', 'borderValue', 'lengthValue', 'sizeValue', 'sizeValues'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QCss::ValueExtractor that Python can read are attributes, 5 in all:
  'declarations', 'f', 'adjustment', 'fontExtracted', 'pal'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::ValueExtractor::~ValueExtractor()': the destructor: Python
    removes its C++ QCss::ValueExtractor by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::ValueExtractor is created at the first use, not by
    'QCss::ValueExtractor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::ValueExtractor back gives a copy the ritual
    made for Python, in a new cute QCss::ValueExtractor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::ValueExtractor'

  #  Qt's '~QCss::ValueExtractor()'. Naming it makes this a value class:
  #  Python owns every C++ QCss::ValueExtractor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss14ValueExtractorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::ValueExtractor, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  declarations = Field()
  f = Field()
  adjustment = Field()
  fontExtracted = Field()
  pal = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @declarations.GET
  def _getDeclarations(self) -> QList[QCss.Declaration]:
    """
    Reads Qt's data member 'QList<QCss::Declaration>
    QCss::ValueExtractor::declarations' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCss::ValueExtractor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Declaration>
    #      QCss::ValueExtractor::declarations
    address = self.uglySide.call(
        'ritual_get_4QCss14ValueExtractor12declarations',
    )
    return QList[QCss.Declaration]._cuteInside(address, self)

  @f.GET
  def _getF(self) -> QFont:
    """
    Reads Qt's data member 'QFont QCss::ValueExtractor::f' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCss::ValueExtractor. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QCss::ValueExtractor::f
    address = self.uglySide.call('ritual_get_4QCss14ValueExtractor1f')
    from . import QFont
    return QFont._cuteInside(address, self)

  @adjustment.GET
  def _getAdjustment(self) -> int:
    """
    Reads Qt's data member 'int QCss::ValueExtractor::adjustment'.
    """
    #  reads the data member int QCss::ValueExtractor::adjustment
    return self.uglySide.call('ritual_get_4QCss14ValueExtractor10adjustment')

  @fontExtracted.GET
  def _getFontExtracted(self) -> int:
    """
    Reads Qt's data member 'int QCss::ValueExtractor::fontExtracted'.
    """
    #  reads the data member int QCss::ValueExtractor::fontExtracted
    return self.uglySide.call(
        'ritual_get_4QCss14ValueExtractor13fontExtracted',
    )

  @pal.GET
  def _getPal(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QCss::ValueExtractor::pal' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCss::ValueExtractor. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPalette QCss::ValueExtractor::pal
    address = self.uglySide.call('ritual_get_4QCss14ValueExtractor3pal')
    from . import QPalette
    return QPalette._cuteInside(address, self)

  @overload(QBrush, QString, int, int, int, int, int)
  @overload(QBrush, QString, int, int, int, int, NoneType)
  @overload(QBrush, QString, int, int, int, NoneType, int)
  @overload(QBrush, QString, int, int, int, NoneType, NoneType)
  @overload(QBrush, QString, int, int, NoneType, int, int)
  @overload(QBrush, QString, int, int, NoneType, int, NoneType)
  @overload(QBrush, QString, int, int, NoneType, NoneType, int)
  @overload(QBrush, QString, int, int, NoneType, NoneType, NoneType)
  @overload(QBrush, QString, int, NoneType, int, int, int)
  @overload(QBrush, QString, int, NoneType, int, int, NoneType)
  @overload(QBrush, QString, int, NoneType, int, NoneType, int)
  @overload(QBrush, QString, int, NoneType, int, NoneType, NoneType)
  @overload(QBrush, QString, int, NoneType, NoneType, int, int)
  @overload(QBrush, QString, int, NoneType, NoneType, int, NoneType)
  @overload(QBrush, QString, int, NoneType, NoneType, NoneType, int)
  @overload(QBrush, QString, int, NoneType, NoneType, NoneType, NoneType)
  @overload(QBrush, QString, NoneType, int, int, int, int)
  @overload(QBrush, QString, NoneType, int, int, int, NoneType)
  @overload(QBrush, QString, NoneType, int, int, NoneType, int)
  @overload(QBrush, QString, NoneType, int, int, NoneType, NoneType)
  @overload(QBrush, QString, NoneType, int, NoneType, int, int)
  @overload(QBrush, QString, NoneType, int, NoneType, int, NoneType)
  @overload(QBrush, QString, NoneType, int, NoneType, NoneType, int)
  @overload(QBrush, QString, NoneType, int, NoneType, NoneType, NoneType)
  @overload(QBrush, QString, NoneType, NoneType, int, int, int)
  @overload(QBrush, QString, NoneType, NoneType, int, int, NoneType)
  @overload(QBrush, QString, NoneType, NoneType, int, NoneType, int)
  @overload(QBrush, QString, NoneType, NoneType, int, NoneType, NoneType)
  @overload(QBrush, QString, NoneType, NoneType, NoneType, int, int)
  @overload(QBrush, QString, NoneType, NoneType, NoneType, int, NoneType)
  @overload(QBrush, QString, NoneType, NoneType, NoneType, NoneType, int)
  @overload(
      QBrush, QString, NoneType, NoneType, NoneType, NoneType, NoneType,
  )
  @overload(QBrush, NoneType, int, int, int, int, int)
  @overload(QBrush, NoneType, int, int, int, int, NoneType)
  @overload(QBrush, NoneType, int, int, int, NoneType, int)
  @overload(QBrush, NoneType, int, int, int, NoneType, NoneType)
  @overload(QBrush, NoneType, int, int, NoneType, int, int)
  @overload(QBrush, NoneType, int, int, NoneType, int, NoneType)
  @overload(QBrush, NoneType, int, int, NoneType, NoneType, int)
  @overload(QBrush, NoneType, int, int, NoneType, NoneType, NoneType)
  @overload(QBrush, NoneType, int, NoneType, int, int, int)
  @overload(QBrush, NoneType, int, NoneType, int, int, NoneType)
  @overload(QBrush, NoneType, int, NoneType, int, NoneType, int)
  @overload(QBrush, NoneType, int, NoneType, int, NoneType, NoneType)
  @overload(QBrush, NoneType, int, NoneType, NoneType, int, int)
  @overload(QBrush, NoneType, int, NoneType, NoneType, int, NoneType)
  @overload(QBrush, NoneType, int, NoneType, NoneType, NoneType, int)
  @overload(QBrush, NoneType, int, NoneType, NoneType, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, int, int, int, int)
  @overload(QBrush, NoneType, NoneType, int, int, int, NoneType)
  @overload(QBrush, NoneType, NoneType, int, int, NoneType, int)
  @overload(QBrush, NoneType, NoneType, int, int, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, int, NoneType, int, int)
  @overload(QBrush, NoneType, NoneType, int, NoneType, int, NoneType)
  @overload(QBrush, NoneType, NoneType, int, NoneType, NoneType, int)
  @overload(QBrush, NoneType, NoneType, int, NoneType, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, int, int, int)
  @overload(QBrush, NoneType, NoneType, NoneType, int, int, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, int, NoneType, int)
  @overload(QBrush, NoneType, NoneType, NoneType, int, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, NoneType, int, int)
  @overload(QBrush, NoneType, NoneType, NoneType, NoneType, int, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, NoneType, NoneType, int)
  @overload(
      QBrush, NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
  )
  @overload(NoneType, QString, int, int, int, int, int)
  @overload(NoneType, QString, int, int, int, int, NoneType)
  @overload(NoneType, QString, int, int, int, NoneType, int)
  @overload(NoneType, QString, int, int, int, NoneType, NoneType)
  @overload(NoneType, QString, int, int, NoneType, int, int)
  @overload(NoneType, QString, int, int, NoneType, int, NoneType)
  @overload(NoneType, QString, int, int, NoneType, NoneType, int)
  @overload(NoneType, QString, int, int, NoneType, NoneType, NoneType)
  @overload(NoneType, QString, int, NoneType, int, int, int)
  @overload(NoneType, QString, int, NoneType, int, int, NoneType)
  @overload(NoneType, QString, int, NoneType, int, NoneType, int)
  @overload(NoneType, QString, int, NoneType, int, NoneType, NoneType)
  @overload(NoneType, QString, int, NoneType, NoneType, int, int)
  @overload(NoneType, QString, int, NoneType, NoneType, int, NoneType)
  @overload(NoneType, QString, int, NoneType, NoneType, NoneType, int)
  @overload(NoneType, QString, int, NoneType, NoneType, NoneType, NoneType)
  @overload(NoneType, QString, NoneType, int, int, int, int)
  @overload(NoneType, QString, NoneType, int, int, int, NoneType)
  @overload(NoneType, QString, NoneType, int, int, NoneType, int)
  @overload(NoneType, QString, NoneType, int, int, NoneType, NoneType)
  @overload(NoneType, QString, NoneType, int, NoneType, int, int)
  @overload(NoneType, QString, NoneType, int, NoneType, int, NoneType)
  @overload(NoneType, QString, NoneType, int, NoneType, NoneType, int)
  @overload(NoneType, QString, NoneType, int, NoneType, NoneType, NoneType)
  @overload(NoneType, QString, NoneType, NoneType, int, int, int)
  @overload(NoneType, QString, NoneType, NoneType, int, int, NoneType)
  @overload(NoneType, QString, NoneType, NoneType, int, NoneType, int)
  @overload(NoneType, QString, NoneType, NoneType, int, NoneType, NoneType)
  @overload(NoneType, QString, NoneType, NoneType, NoneType, int, int)
  @overload(NoneType, QString, NoneType, NoneType, NoneType, int, NoneType)
  @overload(NoneType, QString, NoneType, NoneType, NoneType, NoneType, int)
  @overload(
      NoneType, QString, NoneType, NoneType, NoneType, NoneType, NoneType,
  )
  @overload(NoneType, NoneType, int, int, int, int, int)
  @overload(NoneType, NoneType, int, int, int, int, NoneType)
  @overload(NoneType, NoneType, int, int, int, NoneType, int)
  @overload(NoneType, NoneType, int, int, int, NoneType, NoneType)
  @overload(NoneType, NoneType, int, int, NoneType, int, int)
  @overload(NoneType, NoneType, int, int, NoneType, int, NoneType)
  @overload(NoneType, NoneType, int, int, NoneType, NoneType, int)
  @overload(NoneType, NoneType, int, int, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, int, NoneType, int, int, int)
  @overload(NoneType, NoneType, int, NoneType, int, int, NoneType)
  @overload(NoneType, NoneType, int, NoneType, int, NoneType, int)
  @overload(NoneType, NoneType, int, NoneType, int, NoneType, NoneType)
  @overload(NoneType, NoneType, int, NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, int, NoneType, NoneType, int, NoneType)
  @overload(NoneType, NoneType, int, NoneType, NoneType, NoneType, int)
  @overload(NoneType, NoneType, int, NoneType, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, int, int, int, int)
  @overload(NoneType, NoneType, NoneType, int, int, int, NoneType)
  @overload(NoneType, NoneType, NoneType, int, int, NoneType, int)
  @overload(NoneType, NoneType, NoneType, int, int, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, int, NoneType, int, int)
  @overload(NoneType, NoneType, NoneType, int, NoneType, int, NoneType)
  @overload(NoneType, NoneType, NoneType, int, NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType, int, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, int, int, int)
  @overload(NoneType, NoneType, NoneType, NoneType, int, int, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, int, NoneType, int)
  @overload(NoneType, NoneType, NoneType, NoneType, int, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, int, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, int)
  @overload(
      NoneType, NoneType, NoneType, NoneType, NoneType, NoneType, NoneType,
  )
  def extractBackground(
      self,
      brush: Optional[QBrush],
      image: Optional[QString],
      repeat: Optional[int],
      alignment: Optional[int],
      origin: Optional[int],
      attachment: Optional[int],
      clip: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractBackground(QBrush *a0,
    QString *a1, Repeat *a2, Qt::Alignment *a3, QCss::Origin *a4,
    QCss::Attachment *a5, QCss::Origin *a6) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractBackground

    Parameters
    ----------

    brush : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    image : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    repeat : Optional[int]
      The address of a 'QCss::Repeat', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    alignment : Optional[int]
      The address of a 'Qt::Alignment', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    origin : Optional[int]
      The address of a 'QCss::Origin', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    attachment : Optional[int]
      The address of a 'QCss::Attachment', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    clip : Optional[int]
      The address of a 'QCss::Origin', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool QCss::ValueExtractor::extractBackground(QBrush *a0, QString *a1,
    #      Repeat *a2, Qt::Alignment *a3, QCss::Origin *a4, QCss::Attachment
    #      *a5, QCss::Origin *a6) const
    return self.uglySide.call(
        'ritual_ZNK4QCss14ValueExtractor17extractBackgroundEP6QBrushP7QStri'
        'ngPNS_6RepeatEP6QFlagsIN2Qt13AlignmentFlagEEPNS_6OriginEPNS_10Atta'
        'chmentESD_',
        self._addressOf(brush), self._addressOf(image), repeat, alignment,
        origin, attachment, clip,
    )

  @overload(QBrush, QBrush, QBrush, QBrush, QBrush, QBrush)
  @overload(QBrush, QBrush, QBrush, QBrush, QBrush, NoneType)
  @overload(QBrush, QBrush, QBrush, QBrush, NoneType, QBrush)
  @overload(QBrush, QBrush, QBrush, QBrush, NoneType, NoneType)
  @overload(QBrush, QBrush, QBrush, NoneType, QBrush, QBrush)
  @overload(QBrush, QBrush, QBrush, NoneType, QBrush, NoneType)
  @overload(QBrush, QBrush, QBrush, NoneType, NoneType, QBrush)
  @overload(QBrush, QBrush, QBrush, NoneType, NoneType, NoneType)
  @overload(QBrush, QBrush, NoneType, QBrush, QBrush, QBrush)
  @overload(QBrush, QBrush, NoneType, QBrush, QBrush, NoneType)
  @overload(QBrush, QBrush, NoneType, QBrush, NoneType, QBrush)
  @overload(QBrush, QBrush, NoneType, QBrush, NoneType, NoneType)
  @overload(QBrush, QBrush, NoneType, NoneType, QBrush, QBrush)
  @overload(QBrush, QBrush, NoneType, NoneType, QBrush, NoneType)
  @overload(QBrush, QBrush, NoneType, NoneType, NoneType, QBrush)
  @overload(QBrush, QBrush, NoneType, NoneType, NoneType, NoneType)
  @overload(QBrush, NoneType, QBrush, QBrush, QBrush, QBrush)
  @overload(QBrush, NoneType, QBrush, QBrush, QBrush, NoneType)
  @overload(QBrush, NoneType, QBrush, QBrush, NoneType, QBrush)
  @overload(QBrush, NoneType, QBrush, QBrush, NoneType, NoneType)
  @overload(QBrush, NoneType, QBrush, NoneType, QBrush, QBrush)
  @overload(QBrush, NoneType, QBrush, NoneType, QBrush, NoneType)
  @overload(QBrush, NoneType, QBrush, NoneType, NoneType, QBrush)
  @overload(QBrush, NoneType, QBrush, NoneType, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, QBrush, QBrush, QBrush)
  @overload(QBrush, NoneType, NoneType, QBrush, QBrush, NoneType)
  @overload(QBrush, NoneType, NoneType, QBrush, NoneType, QBrush)
  @overload(QBrush, NoneType, NoneType, QBrush, NoneType, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, QBrush, QBrush)
  @overload(QBrush, NoneType, NoneType, NoneType, QBrush, NoneType)
  @overload(QBrush, NoneType, NoneType, NoneType, NoneType, QBrush)
  @overload(QBrush, NoneType, NoneType, NoneType, NoneType, NoneType)
  @overload(NoneType, QBrush, QBrush, QBrush, QBrush, QBrush)
  @overload(NoneType, QBrush, QBrush, QBrush, QBrush, NoneType)
  @overload(NoneType, QBrush, QBrush, QBrush, NoneType, QBrush)
  @overload(NoneType, QBrush, QBrush, QBrush, NoneType, NoneType)
  @overload(NoneType, QBrush, QBrush, NoneType, QBrush, QBrush)
  @overload(NoneType, QBrush, QBrush, NoneType, QBrush, NoneType)
  @overload(NoneType, QBrush, QBrush, NoneType, NoneType, QBrush)
  @overload(NoneType, QBrush, QBrush, NoneType, NoneType, NoneType)
  @overload(NoneType, QBrush, NoneType, QBrush, QBrush, QBrush)
  @overload(NoneType, QBrush, NoneType, QBrush, QBrush, NoneType)
  @overload(NoneType, QBrush, NoneType, QBrush, NoneType, QBrush)
  @overload(NoneType, QBrush, NoneType, QBrush, NoneType, NoneType)
  @overload(NoneType, QBrush, NoneType, NoneType, QBrush, QBrush)
  @overload(NoneType, QBrush, NoneType, NoneType, QBrush, NoneType)
  @overload(NoneType, QBrush, NoneType, NoneType, NoneType, QBrush)
  @overload(NoneType, QBrush, NoneType, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, QBrush, QBrush, QBrush, QBrush)
  @overload(NoneType, NoneType, QBrush, QBrush, QBrush, NoneType)
  @overload(NoneType, NoneType, QBrush, QBrush, NoneType, QBrush)
  @overload(NoneType, NoneType, QBrush, QBrush, NoneType, NoneType)
  @overload(NoneType, NoneType, QBrush, NoneType, QBrush, QBrush)
  @overload(NoneType, NoneType, QBrush, NoneType, QBrush, NoneType)
  @overload(NoneType, NoneType, QBrush, NoneType, NoneType, QBrush)
  @overload(NoneType, NoneType, QBrush, NoneType, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, QBrush, QBrush, QBrush)
  @overload(NoneType, NoneType, NoneType, QBrush, QBrush, NoneType)
  @overload(NoneType, NoneType, NoneType, QBrush, NoneType, QBrush)
  @overload(NoneType, NoneType, NoneType, QBrush, NoneType, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, QBrush, QBrush)
  @overload(NoneType, NoneType, NoneType, NoneType, QBrush, NoneType)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, QBrush)
  @overload(NoneType, NoneType, NoneType, NoneType, NoneType, NoneType)
  def extractPalette(
      self,
      foreground: Optional[QBrush],
      selectedForeground: Optional[QBrush],
      selectedBackground: Optional[QBrush],
      alternateBackground: Optional[QBrush],
      placeHolderTextForeground: Optional[QBrush],
      accent: Optional[QBrush],
  ) -> bool:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractPalette(QBrush *foreground,
    QBrush *selectedForeground, QBrush *selectedBackground, QBrush
    *alternateBackground, QBrush *placeHolderTextForeground, QBrush *accent)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractPalette

    Parameters
    ----------

    foreground : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    selectedForeground : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    selectedBackground : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    alternateBackground : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    placeHolderTextForeground : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    accent : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCss::ValueExtractor::extractPalette(QBrush *foreground, QBrush
    #      *selectedForeground, QBrush *selectedBackground, QBrush
    #      *alternateBackground, QBrush *placeHolderTextForeground, QBrush
    #      *accent) const
    return self.uglySide.call(
        'ritual_ZNK4QCss14ValueExtractor14extractPaletteEP6QBrushS2_S2_S2_S'
        '2_S2_',
        self._addressOf(foreground), self._addressOf(selectedForeground),
        self._addressOf(selectedBackground),
        self._addressOf(alternateBackground),
        self._addressOf(placeHolderTextForeground), self._addressOf(accent),
    )

  def extractStyleFeatures(self) -> int:
    """
    Calls Qt's 'int QCss::ValueExtractor::extractStyleFeatures() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractStyleFeatures
    """
    #  int QCss::ValueExtractor::extractStyleFeatures() const
    return self.uglySide.call(
        'ritual_ZNK4QCss14ValueExtractor20extractStyleFeaturesEv',
    )

  @overload(QIcon, int, QSize)
  @overload(QIcon, int, NoneType)
  @overload(QIcon, NoneType, QSize)
  @overload(QIcon, NoneType, NoneType)
  @overload(NoneType, int, QSize)
  @overload(NoneType, int, NoneType)
  @overload(NoneType, NoneType, QSize)
  @overload(NoneType, NoneType, NoneType)
  def extractImage(
      self,
      icon: Optional[QIcon],
      a: Optional[int],
      size: Optional[QSize],
  ) -> bool:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractImage(QIcon *icon,
    Qt::Alignment *a, QSize *size) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractImage

    Parameters
    ----------

    icon : Optional[QIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : Optional[int]
      The address of a 'Qt::Alignment', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    size : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCss::ValueExtractor::extractImage(QIcon *icon, Qt::Alignment *a,
    #      QSize *size) const
    return self.uglySide.call(
        'ritual_ZNK4QCss14ValueExtractor12extractImageEP5QIconP6QFlagsIN2Qt'
        '13AlignmentFlagEEP5QSize',
        self._addressOf(icon), a, self._addressOf(size),
    )

  @overload(QIcon, QSize)
  @overload(QIcon, NoneType)
  @overload(NoneType, QSize)
  @overload(NoneType, NoneType)
  def extractIcon(
      self,
      icon: Optional[QIcon],
      size: Optional[QSize],
  ) -> bool:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractIcon(QIcon *icon, QSize
    *size) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractIcon

    Parameters
    ----------

    icon : Optional[QIcon]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QCss::ValueExtractor::extractIcon(QIcon *icon, QSize *size) const
    return self.uglySide.call(
        'ritual_ZNK4QCss14ValueExtractor11extractIconEP5QIconP5QSize',
        self._addressOf(icon), self._addressOf(size),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @declarations.SET
  def _setDeclarations(self, value: QList[QCss.Declaration]) -> None:
    """
    Writes Qt's data member 'QList<QCss::Declaration>
    QCss::ValueExtractor::declarations'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.Declaration](value)
    if not isinstance(value, QList[QCss.Declaration]):
      raise TypeException('declarations', value, QList[QCss.Declaration])
    #  writes the data member QList<Declaration>
    #      QCss::ValueExtractor::declarations
    self.uglySide.call(
        'ritual_set_4QCss14ValueExtractor12declarations',
        self._valueOf(value),
    )

  @f.SET
  def _setF(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QCss::ValueExtractor::f'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('f', value, QFont)
    #  writes the data member QFont QCss::ValueExtractor::f
    self.uglySide.call(
        'ritual_set_4QCss14ValueExtractor1f', self._valueOf(value),
    )

  @adjustment.SET
  def _setAdjustment(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::ValueExtractor::adjustment'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('adjustment', value, int)
    #  writes the data member int QCss::ValueExtractor::adjustment
    self.uglySide.call('ritual_set_4QCss14ValueExtractor10adjustment', value)

  @fontExtracted.SET
  def _setFontExtracted(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::ValueExtractor::fontExtracted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fontExtracted', value, int)
    #  writes the data member int QCss::ValueExtractor::fontExtracted
    self.uglySide.call(
        'ritual_set_4QCss14ValueExtractor13fontExtracted', value,
    )

  @pal.SET
  def _setPal(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QCss::ValueExtractor::pal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('pal', value, QPalette)
    #  writes the data member QPalette QCss::ValueExtractor::pal
    self.uglySide.call(
        'ritual_set_4QCss14ValueExtractor3pal', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ValueExtractor:
    """
    Gives a new QCss::ValueExtractor made by Qt's copy constructor: a C++
    QCss::ValueExtractor of its own, which Python owns, holding what this one
    holds.
    """
    return ValueExtractor(self)

  def __deepcopy__(self, memo: dict) -> ValueExtractor:
    """As '__copy__': C++ copies a QCss::ValueExtractor whole."""
    return ValueExtractor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[WAIT['QCss.Declaration']])
  @overload(QList[WAIT['QCss.Declaration']], QPalette)
  def __init__(
      self,
      declarations: QList[QCss.Declaration],
      pal: Optional[QPalette] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCss::ValueExtractor::ValueExtractor(const QList<Declaration>
    &declarations, const QPalette &a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#ValueExtractor

    Parameters
    ----------

    declarations : QList[QCss.Declaration]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    pal : Optional[QPalette]
      Passed on as a value: Qt reads the C++ QPalette, which stays Python's
      own. May be left out, as in Qt: a new 'QPalette()' is then passed on.
    """
    #  QCss::ValueExtractor::ValueExtractor(const QList<Declaration>
    #      &declarations, const QPalette &a1)
    if pal is None:
      from . import QPalette
      pal = QPalette()
    self._noteCreation(ValueExtractor, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN4QCss14ValueExtractorC1ERK5QListINS_11DeclarationEERK8QPa'
        'lette',
        self._valueOf(declarations), self._valueOf(pal),
    ))

  @overload(THIS)
  def __init__(self, other: ValueExtractor) -> None:
    """
    Notes what was given, for Qt's
    'QCss::ValueExtractor::ValueExtractor(const QCss::ValueExtractor
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#ValueExtractor

    Parameters
    ----------

    other : ValueExtractor
      Passed on as a value: Qt reads the C++ QCss::ValueExtractor, which
      stays Python's own.
    """
    #  QCss::ValueExtractor::ValueExtractor(const QCss::ValueExtractor
    #      &other)
    self._noteCreation(ValueExtractor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss14ValueExtractorC1ERKS0_',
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

  @overload(QFont)
  @overload(NoneType)
  def extractFont(self, font: Optional[QFont]) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractFont(QFont *font, int
    *fontSizeAdjustment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractFont

    Parameters
    ----------

    font : Optional[QFont]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'fontSizeAdjustment'.
    """
    #  bool QCss::ValueExtractor::extractFont(QFont *font, int
    #      *fontSizeAdjustment)
    fontSizeAdjustment = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor11extractFontEP5QFontPi',
        self._addressOf(font), ctypes.addressof(fontSizeAdjustment),
    )
    return given, fontSizeAdjustment.value

  @overload()
  def extractFont(self) -> None:
    """
    Calls Qt's 'void QCss::ValueExtractor::extractFont()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractFont
    """
    #  void QCss::ValueExtractor::extractFont()
    self.uglySide.call('ritual_ZN4QCss14ValueExtractor11extractFontEv')

  def extractGeometry(self) -> Tuple[bool, int, int, int, int, int, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractGeometry(int *w, int *h,
    int *minw, int *minh, int *maxw, int *maxh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractGeometry

    Returns
    -------

    Tuple[bool, int, int, int, int, int, int]
      What Qt gave back. Then what Qt left in 'w', 'h', 'minw', 'minh',
      'maxw' and 'maxh'.
    """
    #  bool QCss::ValueExtractor::extractGeometry(int *w, int *h, int *minw,
    #      int *minh, int *maxw, int *maxh)
    w = ctypes.c_int()
    h = ctypes.c_int()
    minw = ctypes.c_int()
    minh = ctypes.c_int()
    maxw = ctypes.c_int()
    maxh = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor15extractGeometryEPiS1_S1_S1_S1_S1_',
        ctypes.addressof(w), ctypes.addressof(h), ctypes.addressof(minw),
        ctypes.addressof(minh), ctypes.addressof(maxw),
        ctypes.addressof(maxh),
    )
    return (
        given, w.value, h.value, minw.value, minh.value, maxw.value,
        maxh.value
    )

  @overload(int, int, int, int)
  @overload(int, int, int, NoneType)
  @overload(int, int, NoneType, int)
  @overload(int, int, NoneType, NoneType)
  @overload(int, NoneType, int, int)
  @overload(int, NoneType, int, NoneType)
  @overload(int, NoneType, NoneType, int)
  @overload(int, NoneType, NoneType, NoneType)
  @overload(NoneType, int, int, int)
  @overload(NoneType, int, int, NoneType)
  @overload(NoneType, int, NoneType, int)
  @overload(NoneType, int, NoneType, NoneType)
  @overload(NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, int, NoneType)
  @overload(NoneType, NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def extractPosition(
      self,
      origin: Optional[int],
      position: Optional[int],
      mode: Optional[int],
      textAlignment: Optional[int],
  ) -> Tuple[bool, int, int, int, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractPosition(int *l, int *t,
    int *r, int *b, QCss::Origin *a4, Qt::Alignment *a5, QCss::PositionMode
    *a6, Qt::Alignment *a7)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractPosition

    Parameters
    ----------

    origin : Optional[int]
      The address of a 'QCss::Origin', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    position : Optional[int]
      The address of a 'Qt::Alignment', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    mode : Optional[int]
      The address of a 'QCss::PositionMode', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    textAlignment : Optional[int]
      The address of a 'Qt::Alignment', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Tuple[bool, int, int, int, int]
      What Qt gave back. Then what Qt left in 'l', 't', 'r' and 'b'.
    """
    #  bool QCss::ValueExtractor::extractPosition(int *l, int *t, int *r, int
    #      *b, QCss::Origin *a4, Qt::Alignment *a5, QCss::PositionMode *a6,
    #      Qt::Alignment *a7)
    l = ctypes.c_int()
    t = ctypes.c_int()
    r = ctypes.c_int()
    b = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor15extractPositionEPiS1_S1_S1_PNS_6Or'
        'iginEP6QFlagsIN2Qt13AlignmentFlagEEPNS_12PositionModeES8_',
        ctypes.addressof(l), ctypes.addressof(t), ctypes.addressof(r),
        ctypes.addressof(b), origin, position, mode, textAlignment,
    )
    return given, l.value, t.value, r.value, b.value

  def extractBox(self) -> Tuple[bool, int, int, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractBox(int *margins, int
    *paddings, int *spacing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractBox

    Returns
    -------

    Tuple[bool, int, int, int]
      What Qt gave back. Then what Qt left in 'margins', 'paddings' and
      'spacing'.
    """
    #  bool QCss::ValueExtractor::extractBox(int *margins, int *paddings, int
    #      *spacing)
    margins = ctypes.c_int()
    paddings = ctypes.c_int()
    spacing = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor10extractBoxEPiS1_S1_',
        ctypes.addressof(margins), ctypes.addressof(paddings),
        ctypes.addressof(spacing),
    )
    return given, margins.value, paddings.value, spacing.value

  @overload(QBrush, int, QSize)
  @overload(QBrush, int, NoneType)
  @overload(QBrush, NoneType, QSize)
  @overload(QBrush, NoneType, NoneType)
  @overload(NoneType, int, QSize)
  @overload(NoneType, int, NoneType)
  @overload(NoneType, NoneType, QSize)
  @overload(NoneType, NoneType, NoneType)
  def extractBorder(
      self,
      colors: Optional[QBrush],
      Styles: Optional[int],
      radii: Optional[QSize],
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractBorder(int *borders, QBrush
    *colors, BorderStyle *Styles, QSize *radii)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractBorder

    Parameters
    ----------

    colors : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Styles : Optional[int]
      The address of a 'QCss::BorderStyle', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    radii : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'borders'.
    """
    #  bool QCss::ValueExtractor::extractBorder(int *borders, QBrush *colors,
    #      BorderStyle *Styles, QSize *radii)
    borders = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor13extractBorderEPiP6QBrushPNS_11Bord'
        'erStyleEP5QSize',
        ctypes.addressof(borders), self._addressOf(colors), Styles,
        self._addressOf(radii),
    )
    return given, borders.value

  @overload(QBrush, int, QSize)
  @overload(QBrush, int, NoneType)
  @overload(QBrush, NoneType, QSize)
  @overload(QBrush, NoneType, NoneType)
  @overload(NoneType, int, QSize)
  @overload(NoneType, int, NoneType)
  @overload(NoneType, NoneType, QSize)
  @overload(NoneType, NoneType, NoneType)
  def extractOutline(
      self,
      colors: Optional[QBrush],
      Styles: Optional[int],
      radii: Optional[QSize],
  ) -> Tuple[bool, int, int]:
    """
    Calls Qt's 'bool QCss::ValueExtractor::extractOutline(int *borders,
    QBrush *colors, BorderStyle *Styles, QSize *radii, int *offsets)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#extractOutline

    Parameters
    ----------

    colors : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Styles : Optional[int]
      The address of a 'QCss::BorderStyle', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    radii : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, int, int]
      What Qt gave back. Then what Qt left in 'borders' and 'offsets'.
    """
    #  bool QCss::ValueExtractor::extractOutline(int *borders, QBrush
    #      *colors, BorderStyle *Styles, QSize *radii, int *offsets)
    borders = ctypes.c_int()
    offsets = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor14extractOutlineEPiP6QBrushPNS_11Bor'
        'derStyleEP5QSizeS1_',
        ctypes.addressof(borders), self._addressOf(colors), Styles,
        self._addressOf(radii), ctypes.addressof(offsets),
    )
    return given, borders.value, offsets.value

  @overload(WAIT['QCss.Declaration'])
  def lengthValues(self, decl: QCss.Declaration) -> int:
    """
    Calls Qt's 'void QCss::ValueExtractor::lengthValues(const Declaration
    &decl, int *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#lengthValues

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    Returns
    -------

    int
      What Qt left in 'm', in that order.
    """
    #  void QCss::ValueExtractor::lengthValues(const Declaration &decl, int
    #      *m)
    m = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor12lengthValuesERKNS_11DeclarationEPi',
        self._valueOf(decl), ctypes.addressof(m),
    )
    return m.value

  @overload(WAIT['QCss.Declaration'])
  def textLength(self, decl: QCss.Declaration) -> QTextLength:
    """
    Calls Qt's 'QTextLength QCss::ValueExtractor::textLength(const
    Declaration &decl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#textLength

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    Returns
    -------

    QTextLength
      A new cute QTextLength around the copy Qt gave back. Python owns it.
    """
    #  QTextLength QCss::ValueExtractor::textLength(const Declaration &decl)
    address = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor10textLengthERKNS_11DeclarationE',
        self._valueOf(decl),
    )
    from . import QTextLength
    return QTextLength._cuteOwning(address)

  @overload(WAIT['QCss.Declaration'], int, QBrush)
  @overload(WAIT['QCss.Declaration'], int, NoneType)
  @overload(WAIT['QCss.Declaration'], NoneType, QBrush)
  @overload(WAIT['QCss.Declaration'], NoneType, NoneType)
  def borderValue(
      self,
      decl: QCss.Declaration,
      style: Optional[int],
      color: Optional[QBrush],
  ) -> int:
    """
    Calls Qt's 'void QCss::ValueExtractor::borderValue(const Declaration
    &decl, int *width, QCss::BorderStyle *style, QBrush *color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#borderValue

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    style : Optional[int]
      The address of a 'QCss::BorderStyle', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    color : Optional[QBrush]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    int
      What Qt left in 'width', in that order.
    """
    #  void QCss::ValueExtractor::borderValue(const Declaration &decl, int
    #      *width, QCss::BorderStyle *style, QBrush *color)
    width = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor11borderValueERKNS_11DeclarationEPiP'
        'NS_11BorderStyleEP6QBrush',
        self._valueOf(decl), ctypes.addressof(width), style,
        self._addressOf(color),
    )
    return width.value

  @overload(WAIT['QCss.Value'])
  def lengthValue(self, v: QCss.Value) -> QCss.LengthData:
    """
    Calls Qt's 'LengthData QCss::ValueExtractor::lengthValue(const Value
    &v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#lengthValue

    Parameters
    ----------

    v : QCss.Value
      Passed on as a value: Qt reads the C++ QCss::Value, which stays
      Python's own.

    Returns
    -------

    QCss.LengthData
      A new cute QCss::LengthData around the copy Qt gave back. Python owns
      it.
    """
    #  LengthData QCss::ValueExtractor::lengthValue(const Value &v)
    address = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor11lengthValueERKNS_5ValueE',
        self._valueOf(v),
    )
    return QCss.LengthData._cuteOwning(address)

  @overload(WAIT['QCss.Declaration'])
  def lengthValue(self, decl: QCss.Declaration) -> int:
    """
    Calls Qt's 'int QCss::ValueExtractor::lengthValue(const Declaration
    &decl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#lengthValue

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.
    """
    #  int QCss::ValueExtractor::lengthValue(const Declaration &decl)
    return self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor11lengthValueERKNS_11DeclarationE',
        self._valueOf(decl),
    )

  @overload(WAIT['QCss.Declaration'])
  def sizeValue(self, decl: QCss.Declaration) -> QSize:
    """
    Calls Qt's 'QSize QCss::ValueExtractor::sizeValue(const Declaration
    &decl)'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-valueextractor.html#sizeValue

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QCss::ValueExtractor::sizeValue(const Declaration &decl)
    address = self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor9sizeValueERKNS_11DeclarationE',
        self._valueOf(decl),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(WAIT['QCss.Declaration'], QSize)
  @overload(WAIT['QCss.Declaration'], NoneType)
  def sizeValues(
      self,
      decl: QCss.Declaration,
      radii: Optional[QSize],
  ) -> None:
    """
    Calls Qt's 'void QCss::ValueExtractor::sizeValues(const Declaration
    &decl, QSize *radii)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcss-valueextractor.html#sizeValues

    Parameters
    ----------

    decl : QCss.Declaration
      Passed on as a value: Qt reads the C++ QCss::Declaration, which stays
      Python's own.

    radii : Optional[QSize]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCss::ValueExtractor::sizeValues(const Declaration &decl, QSize
    #      *radii)
    self.uglySide.call(
        'ritual_ZN4QCss14ValueExtractor10sizeValuesERKNS_11DeclarationEP5QS'
        'ize',
        self._valueOf(decl), self._addressOf(radii),
    )
