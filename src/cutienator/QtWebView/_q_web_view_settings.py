"""
QWebViewSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebView/qwebviewsettings.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', the class docstring, written by hand on 2026-12-12 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute


class QWebViewSettings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebViewSettings: a plain Python object standing in
  front of one C++ QWebViewSettings.

  What exists
  -----------

  Every function of Qt's QWebViewSettings that has a ritual and that Python
  can call so far, 2 names in all: 'testAttribute', 'setAttribute'. None can
  be made from Python: one comes out of a function of another class that
  gives one back.

  What has no ritual
  ------------------

  11 of the 13 functions Qt declares: 7 not a gap; 4 forbidden.

  What to expect
  --------------

  - The C++ QWebViewSettings is created at the first use, not by
    'QWebViewSettings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebViewSettings.
  - 'doSetAttribute' and 'doTestAttribute', which Qt declares private and '=
    0', stay in '__virtual_left_out__': Qt declares the constructor and the
    destructor of QWebViewSettings private as well, for its friend
    QWebViewSettingsPrivate alone, so no class of C++ can be built on it, and
    so no Cute++ class can hand these two to Python. The settings of a
    QWebView come from its 'settings()', Qt's own. The road: none in Qt's
    public API. Written by hand on 2026-12-12.
  """

  #  The enums Qt writes inside QWebViewSettings, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class WebAttribute(CuteNum, scoped=True):
    """
    The enum 'QWebViewSettings::WebAttribute' of Qt, with the 4 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    LocalStorageEnabled = Kee[int](0)
    JavaScriptEnabled = Kee[int](1)
    AllowFileAccess = Kee[int](2)
    LocalContentCanAccessFileUrls = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebViewSettings'

  #  The functions Qt calls itself that QWebViewSettings is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'doSetAttribute': (
          'void QWebViewSettings::doSetAttribute(WebAttribute, bool)',
      ),
      'doTestAttribute': (
          'bool QWebViewSettings::doTestAttribute(WebAttribute) const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WebAttribute)
  def testAttribute(self, attribute: WebAttribute) -> bool:
    """
    Calls Qt's 'bool QWebViewSettings::testAttribute(WebAttribute attribute)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebviewsettings.html#testAttribute

    Parameters
    ----------

    attribute : WebAttribute
      Passed on as its number.
    """
    #  bool QWebViewSettings::testAttribute(WebAttribute attribute) const
    return self.uglySide.call(
        'ritual_ZNK16QWebViewSettings13testAttributeENS_12WebAttributeE',
        attribute.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WebAttribute, bool)
  def setAttribute(self, attribute: WebAttribute, value: bool) -> None:
    """
    Calls Qt's 'void QWebViewSettings::setAttribute(WebAttribute attribute,
    bool value)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebviewsettings.html#setAttribute

    Parameters
    ----------

    attribute : WebAttribute
      Passed on as its number.

    value : bool
      Passed on as it is.
    """
    #  void QWebViewSettings::setAttribute(WebAttribute attribute, bool
    #      value)
    self.uglySide.call(
        'ritual_ZN16QWebViewSettings12setAttributeENS_12WebAttributeEb',
        attribute.value, value,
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
