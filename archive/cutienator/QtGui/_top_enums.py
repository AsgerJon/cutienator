"""
The 7 enums Qt writes at the top of QtGui, inside no class and no namespace,
each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class HB_Compat_Error(CuteNum):
  """The enum 'HB_Compat_Error' of Qt, with the 5 names Qt gives in it."""

  Err_Ok = Kee[int](0)
  Err_Not_Covered = Kee[int](65535)
  Err_Invalid_Argument = Kee[int](6758)
  Err_Invalid_SubTable_Format = Kee[int](5503)
  Err_Invalid_SubTable = Kee[int](5488)


class LayoutSide(CuteNum):
  """The enum 'LayoutSide' of Qt, with the 4 names Qt gives in it."""

  Left = Kee[int](0)
  Top = Kee[int](1)
  Right = Kee[int](2)
  Bottom = Kee[int](3)


class QRhiTargetRectBoundMode(CuteNum):
  """
  The enum 'QRhiTargetRectBoundMode' of Qt, with the 2 names Qt gives in it.
  """

  UnBounded = Kee[int](0)
  Bounded = Kee[int](1)


class QT_FT_Glyph_Format_(CuteNum):
  """
  The enum 'QT_FT_Glyph_Format_' of Qt, with the 5 names Qt gives in it.
  """

  QT_FT_GLYPH_FORMAT_NONE = Kee[int](0)
  QT_FT_GLYPH_FORMAT_COMPOSITE = Kee[int](1668246896)
  QT_FT_GLYPH_FORMAT_BITMAP = Kee[int](1651078259)
  QT_FT_GLYPH_FORMAT_OUTLINE = Kee[int](1869968492)
  QT_FT_GLYPH_FORMAT_PLOTTER = Kee[int](1886154612)


class QT_FT_Pixel_Mode_(CuteNum):
  """The enum 'QT_FT_Pixel_Mode_' of Qt, with the 8 names Qt gives in it."""

  QT_FT_PIXEL_MODE_NONE = Kee[int](0)
  QT_FT_PIXEL_MODE_MONO = Kee[int](1)
  QT_FT_PIXEL_MODE_GRAY = Kee[int](2)
  QT_FT_PIXEL_MODE_GRAY2 = Kee[int](3)
  QT_FT_PIXEL_MODE_GRAY4 = Kee[int](4)
  QT_FT_PIXEL_MODE_LCD = Kee[int](5)
  QT_FT_PIXEL_MODE_LCD_V = Kee[int](6)
  QT_FT_PIXEL_MODE_MAX = Kee[int](7)


class QTextHTMLElements(CuteNum):
  """The enum 'QTextHTMLElements' of Qt, with the 61 names Qt gives in it."""

  Html_unknown = Kee[int](-1)
  Html_qt = Kee[int](0)
  Html_body = Kee[int](1)
  Html_a = Kee[int](2)
  Html_em = Kee[int](3)
  Html_i = Kee[int](4)
  Html_big = Kee[int](5)
  Html_small = Kee[int](6)
  Html_strong = Kee[int](7)
  Html_b = Kee[int](8)
  Html_cite = Kee[int](9)
  Html_address = Kee[int](10)
  Html_var = Kee[int](11)
  Html_dfn = Kee[int](12)
  Html_h1 = Kee[int](13)
  Html_h2 = Kee[int](14)
  Html_h3 = Kee[int](15)
  Html_h4 = Kee[int](16)
  Html_h5 = Kee[int](17)
  Html_h6 = Kee[int](18)
  Html_p = Kee[int](19)
  Html_center = Kee[int](20)
  Html_font = Kee[int](21)
  Html_ul = Kee[int](22)
  Html_ol = Kee[int](23)
  Html_li = Kee[int](24)
  Html_code = Kee[int](25)
  Html_tt = Kee[int](26)
  Html_kbd = Kee[int](27)
  Html_samp = Kee[int](28)
  Html_img = Kee[int](29)
  Html_br = Kee[int](30)
  Html_hr = Kee[int](31)
  Html_sub = Kee[int](32)
  Html_sup = Kee[int](33)
  Html_pre = Kee[int](34)
  Html_blockquote = Kee[int](35)
  Html_head = Kee[int](36)
  Html_div = Kee[int](37)
  Html_span = Kee[int](38)
  Html_dl = Kee[int](39)
  Html_dt = Kee[int](40)
  Html_dd = Kee[int](41)
  Html_u = Kee[int](42)
  Html_s = Kee[int](43)
  Html_del = Kee[int](44)
  Html_nobr = Kee[int](45)
  Html_table = Kee[int](46)
  Html_tr = Kee[int](47)
  Html_td = Kee[int](48)
  Html_th = Kee[int](49)
  Html_thead = Kee[int](50)
  Html_tbody = Kee[int](51)
  Html_tfoot = Kee[int](52)
  Html_caption = Kee[int](53)
  Html_html = Kee[int](54)
  Html_style = Kee[int](55)
  Html_title = Kee[int](56)
  Html_meta = Kee[int](57)
  Html_link = Kee[int](58)
  Html_script = Kee[int](59)


class QtPixelOrder(CuteNum):
  """The enum 'QtPixelOrder' of Qt, with the 2 names Qt gives in it."""

  PixelOrderRGB = Kee[int](0)
  PixelOrderBGR = Kee[int](1)
