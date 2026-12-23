//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtWidgets: one ritual for each form.
#include <QtWidgets/qdrawutil.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpalette.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qrect.h>
#include <QtCore/qmargins.h>

//  Whether a painter is painting. Qt looks in every function of QPainter and
//  says so, but not in these, which ended the program (the ledger's P247).
static bool cutePaints(const QPainter *painter, const char *name) {
  if (painter->isActive()) return true;
  qWarning("%s: Painter not active", name);
  return false;
}

//  void qDrawShadeRect(QPainter *p, int x, int y, int w, int h, const
//      QPalette &pal, bool sunken, int lineWidth, int midLineWidth, const
//      QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_rect_1(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    int midLineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawShadeRect")) return;
  qDrawShadeRect(p, x, y, w, h, *pal, sunken, lineWidth, midLineWidth, fill);
}

//  void qDrawShadeRect(QPainter *p, const QRect &r, const QPalette &pal,
//      bool sunken, int lineWidth, int midLineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_rect_2(
    QPainter *p,
    const QRect *r,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    int midLineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawShadeRect")) return;
  qDrawShadeRect(p, *r, *pal, sunken, lineWidth, midLineWidth, fill);
}

//  void qDrawShadePanel(QPainter *p, int x, int y, int w, int h, const
//      QPalette &pal, bool sunken, int lineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_panel_1(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawShadePanel")) return;
  qDrawShadePanel(p, x, y, w, h, *pal, sunken, lineWidth, fill);
}

//  void qDrawShadePanel(QPainter *p, const QRect &r, const QPalette &pal,
//      bool sunken, int lineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_panel_2(
    QPainter *p,
    const QRect *r,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawShadePanel")) return;
  qDrawShadePanel(p, *r, *pal, sunken, lineWidth, fill);
}

//  void qDrawWinButton(QPainter *p, int x, int y, int w, int h, const
//      QPalette &pal, bool sunken, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_win_button_1(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    const QPalette *pal,
    bool sunken,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawWinButton")) return;
  qDrawWinButton(p, x, y, w, h, *pal, sunken, fill);
}

//  void qDrawWinButton(QPainter *p, const QRect &r, const QPalette &pal,
//      bool sunken, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_win_button_2(
    QPainter *p,
    const QRect *r,
    const QPalette *pal,
    bool sunken,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawWinButton")) return;
  qDrawWinButton(p, *r, *pal, sunken, fill);
}

//  void qDrawWinPanel(QPainter *p, int x, int y, int w, int h, const
//      QPalette &pal, bool sunken, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_win_panel_1(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    const QPalette *pal,
    bool sunken,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawWinPanel")) return;
  qDrawWinPanel(p, x, y, w, h, *pal, sunken, fill);
}

//  void qDrawWinPanel(QPainter *p, const QRect &r, const QPalette &pal, bool
//      sunken, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_win_panel_2(
    QPainter *p,
    const QRect *r,
    const QPalette *pal,
    bool sunken,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawWinPanel")) return;
  qDrawWinPanel(p, *r, *pal, sunken, fill);
}

//  void qDrawPlainRect(QPainter *p, int x, int y, int w, int h, const QColor
//      &color, int lineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_plain_rect_1(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    const QColor *color,
    int lineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawPlainRect")) return;
  qDrawPlainRect(p, x, y, w, h, *color, lineWidth, fill);
}

//  void qDrawPlainRect(QPainter *p, const QRect &r, const QColor &color, int
//      lineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_plain_rect_2(
    QPainter *p,
    const QRect *r,
    const QColor *color,
    int lineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawPlainRect")) return;
  qDrawPlainRect(p, *r, *color, lineWidth, fill);
}

//  void qDrawPlainRoundedRect(QPainter *p, int x, int y, int w, int h, qreal
//      rx, qreal ry, const QColor &color, int lineWidth, const QBrush *fill)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_plain_rounded_rect(
    QPainter *p,
    int x,
    int y,
    int w,
    int h,
    double rx,
    double ry,
    const QColor *color,
    int lineWidth,
    const QBrush *fill) {
  if (!cutePaints(p, "qDrawPlainRoundedRect")) return;
  qDrawPlainRoundedRect(p, x, y, w, h, rx, ry, *color, lineWidth, fill);
}

//  void qDrawShadeLine(QPainter *p, int x1, int y1, int x2, int y2, const
//      QPalette &pal, bool sunken, int lineWidth, int midLineWidth)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_line_1(
    QPainter *p,
    int x1,
    int y1,
    int x2,
    int y2,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    int midLineWidth) {
  if (!cutePaints(p, "qDrawShadeLine")) return;
  qDrawShadeLine(p, x1, y1, x2, y2, *pal, sunken, lineWidth, midLineWidth);
}

//  void qDrawShadeLine(QPainter *p, const QPoint &p1, const QPoint &p2,
//      const QPalette &pal, bool sunken, int lineWidth, int midLineWidth)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_shade_line_2(
    QPainter *p,
    const QPoint *p1,
    const QPoint *p2,
    const QPalette *pal,
    bool sunken,
    int lineWidth,
    int midLineWidth) {
  if (!cutePaints(p, "qDrawShadeLine")) return;
  qDrawShadeLine(p, *p1, *p2, *pal, sunken, lineWidth, midLineWidth);
}

//  void qDrawBorderPixmap(QPainter *painter, const QRect &target, const
//      QMargins &margins, const QPixmap &pixmap)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_border_pixmap_1(
    QPainter *painter,
    const QRect *target,
    const QMargins *margins,
    const QPixmap *pixmap) {
  if (!cutePaints(painter, "qDrawBorderPixmap")) return;
  qDrawBorderPixmap(painter, *target, *margins, *pixmap);
}

//  void qDrawBorderPixmap(QPainter *painter, const QRect &targetRect, const
//      QMargins &targetMargins, const QPixmap &pixmap, const QRect
//      &sourceRect, const QMargins &sourceMargins, const QTileRules &rules)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_draw_border_pixmap_2(
    QPainter *painter,
    const QRect *targetRect,
    const QMargins *targetMargins,
    const QPixmap *pixmap,
    const QRect *sourceRect,
    const QMargins *sourceMargins,
    const QTileRules *rules) {
  if (!cutePaints(painter, "qDrawBorderPixmap")) return;
  qDrawBorderPixmap(
      painter, *targetRect, *targetMargins, *pixmap, *sourceRect,
      *sourceMargins, rules ? *rules : QTileRules());
}
