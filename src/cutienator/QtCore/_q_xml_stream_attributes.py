"""
QXmlStreamAttributes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__empty_ritual__', 'append', written by hand on 2026-12-17 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QXmlStreamAttribute
else:
  #  The cute class this file names and is not built on. It is brought in by
  #  the program that uses it, and whatever names it waits until then; see
  #  'WAIT'.
  QXmlStreamAttribute = WAIT['QXmlStreamAttribute']


class QXmlStreamAttributes(QList[QXmlStreamAttribute]):
  """
  The cute side of Qt's QXmlStreamAttributes: a plain Python object standing
  in front of one C++ QXmlStreamAttributes.

  C++ hands a QXmlStreamAttributes around as a copy, so every C++
  QXmlStreamAttributes behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  It is a list of QXmlStreamAttribute, as in Qt: 'append', 'len', '[0]', a
  loop and whatever else a 'QList[QXmlStreamAttribute]' has, it has as well;
  see 'QList'. A function taking such a list takes it too, and one taking a
  QXmlStreamAttributes takes a list or a tuple of Python.

  What exists
  -----------

  Every function of Qt's QXmlStreamAttributes that has a ritual and that
  Python can call so far, 3 names in all: 'value', 'append', 'hasAttribute'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlStreamAttributes::~QXmlStreamAttributes()': the destructor:
    Python removes its C++ QXmlStreamAttributes by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QXmlStreamAttributes is created by 'QXmlStreamAttributes(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QXmlStreamAttributes back gives a copy the ritual
    made for Python, in a new cute QXmlStreamAttributes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlStreamAttributes'

  #  Qt's '~QXmlStreamAttributes()'. Naming it makes this a value class:
  #  Python owns every C++ QXmlStreamAttributes behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QXmlStreamAttributesD1Ev'

  #  The ritual making an empty one, for what is made of a list of Python;
  #  see 'QList'. By hand, as is the class this one is built on.
  __empty_ritual__ = 'ritual_ZN20QXmlStreamAttributesC1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str)
  def value(self, namespaceUri: str, name: str) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttributes::value(QAnyStringView
    namespaceUri, QAnyStringView name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattributes.html#value

    Parameters
    ----------

    namespaceUri : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttributes::value(QAnyStringView namespaceUri,
    #      QAnyStringView name) const
    return self.uglySide.call(
        'ritual_ZNK20QXmlStreamAttributes5valueE14QAnyStringViewS0_',
        namespaceUri, name,
    )

  @overload(str)
  def value(self, qualifiedName: str) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamAttributes::value(QAnyStringView
    qualifiedName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattributes.html#value

    Parameters
    ----------

    qualifiedName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamAttributes::value(QAnyStringView qualifiedName)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QXmlStreamAttributes5valueE14QAnyStringView',
        qualifiedName,
    )

  @overload(str)
  def hasAttribute(self, qualifiedName: str) -> bool:
    """
    Calls Qt's 'bool QXmlStreamAttributes::hasAttribute(QAnyStringView
    qualifiedName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattributes.html#hasAttribute

    Parameters
    ----------

    qualifiedName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QXmlStreamAttributes::hasAttribute(QAnyStringView qualifiedName)
    #      const
    return self.uglySide.call(
        'ritual_ZNK20QXmlStreamAttributes12hasAttributeE14QAnyStringView',
        qualifiedName,
    )

  @overload(str, str)
  def hasAttribute(self, namespaceUri: str, name: str) -> bool:
    """
    Calls Qt's 'bool QXmlStreamAttributes::hasAttribute(QAnyStringView
    namespaceUri, QAnyStringView name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattributes.html#hasAttribute

    Parameters
    ----------

    namespaceUri : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QXmlStreamAttributes::hasAttribute(QAnyStringView namespaceUri,
    #      QAnyStringView name) const
    return self.uglySide.call(
        'ritual_ZNK20QXmlStreamAttributes12hasAttributeE14QAnyStringViewS0_',
        namespaceUri, name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QXmlStreamAttributes:
    """
    Gives a new QXmlStreamAttributes made by Qt's copy constructor: a C++
    QXmlStreamAttributes of its own, which Python owns, holding what this one
    holds.
    """
    return QXmlStreamAttributes(self)

  def __deepcopy__(self, memo: dict) -> QXmlStreamAttributes:
    """As '__copy__': C++ copies a QXmlStreamAttributes whole."""
    return QXmlStreamAttributes(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamAttributes::QXmlStreamAttributes()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattributes.html#QXmlStreamAttributes
    """
    #  QXmlStreamAttributes::QXmlStreamAttributes()
    self._noteCreation(QXmlStreamAttributes, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QXmlStreamAttributesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QXmlStreamAttributes) -> None:
    """
    Calls Qt's 'QXmlStreamAttributes::QXmlStreamAttributes(const
    QXmlStreamAttributes &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamattributes.html#QXmlStreamAttributes

    Parameters
    ----------

    other : QXmlStreamAttributes
      Passed on as a value: Qt reads the C++ QXmlStreamAttributes, which
      stays Python's own.
    """
    #  QXmlStreamAttributes::QXmlStreamAttributes(const QXmlStreamAttributes
    #      &other)
    self._noteCreation(QXmlStreamAttributes, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QXmlStreamAttributesC1ERKS_',
        self._valueOf(other),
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

  @overload(str, str, str)
  def append(self, namespaceUri: str, name: str, value: str) -> None:
    """
    Calls Qt's 'void QXmlStreamAttributes::append(const QString
    &namespaceUri, const QString &name, const QString &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattributes.html#append

    Parameters
    ----------

    namespaceUri : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamAttributes::append(const QString &namespaceUri, const
    #      QString &name, const QString &value)
    self.uglySide.call(
        'ritual_ZN20QXmlStreamAttributes6appendERK7QStringS2_S2_',
        namespaceUri, name, value,
    )

  @overload(str, str)
  def append(self, qualifiedName: str, value: str) -> None:
    """
    Calls Qt's 'void QXmlStreamAttributes::append(const QString
    &qualifiedName, const QString &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamattributes.html#append

    Parameters
    ----------

    qualifiedName : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamAttributes::append(const QString &qualifiedName, const
    #      QString &value)
    self.uglySide.call(
        'ritual_ZN20QXmlStreamAttributes6appendERK7QStringS2_',
        qualifiedName, value,
    )

  @overload(object)
  def append(self, value: object) -> None:
    """
    Calls Qt's 'void QList<QXmlStreamAttribute>::append(const
    QXmlStreamAttribute &value)', which Qt's class takes from its list, and
    adds each attribute of a list or a tuple; see 'QList.append'.

    Raises
    ------

    TypeError
      It is no QXmlStreamAttribute, or one of the list is none.
    """
    QList.append(self, value)
