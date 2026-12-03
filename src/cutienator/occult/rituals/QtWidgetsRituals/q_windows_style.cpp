//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwindowsstyle_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qwindowsstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qicon.h>
#include <QtCore/qpoint.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qpalette.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QWindowsStyle may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWindowsStyle : QWindowsStyle {
  using QWindowsStyle::eventFilter;
};

//  A QWindowsStyle that Python can take functions over in. Every QWindowsStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall0)(const void *, QApplication *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall1)(const void *, QApplication *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall2)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall3)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall4)(const void *, QPalette *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall5)(const void *, int, const QStyleOption *, QPainter *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall6)(const void *, int, const QStyleOption *, QPainter *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef const QRect * (*CuteQWindowsStyleCall7)(const void *, int, const QStyleOption *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef void (*CuteQWindowsStyleCall8)(const void *, int, const QStyleOptionComplex *, QPainter *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef const QSize * (*CuteQWindowsStyleCall9)(const void *, int, const QStyleOption *, const QSize *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef int (*CuteQWindowsStyleCall10)(const void *, int, const QStyleOption *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef int (*CuteQWindowsStyleCall11)(const void *, int, const QStyleOption *, const QWidget *, QStyleHintReturn *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef const QPixmap * (*CuteQWindowsStyleCall12)(const void *, int, const QStyleOption *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
typedef const QIcon * (*CuteQWindowsStyleCall13)(const void *, int, const QStyleOption *, const QWidget *, int *);
#endif  // QT_CONFIG(style_windows)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(style_windows)
typedef bool (*CuteQWindowsStyleCall14)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(style_windows)
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQWindowsStyleCall15)(const void *, int, const QStyleOptionComplex *, const QPoint *, const QWidget *, int *);
typedef const QRect * (*CuteQWindowsStyleCall16)(const void *, int, const QStyleOptionComplex *, int, const QWidget *, int *);
typedef const QPixmap * (*CuteQWindowsStyleCall17)(const void *, int, const QPixmap *, const QStyleOption *, int *);
typedef int (*CuteQWindowsStyleCall18)(const void *, int, int, int, const QStyleOption *, const QWidget *, int *);
typedef const QRect * (*CuteQWindowsStyleCall19)(const void *, const QFontMetrics *, const QRect *, int, bool, const QString *, int *);
typedef const QRect * (*CuteQWindowsStyleCall20)(const void *, const QRect *, int, const QPixmap *, int *);
typedef void (*CuteQWindowsStyleCall21)(const void *, QPainter *, const QRect *, int, const QPalette *, bool, const QString *, int, int *);
typedef void (*CuteQWindowsStyleCall22)(const void *, QPainter *, const QRect *, int, const QPixmap *, int *);
typedef const QPalette * (*CuteQWindowsStyleCall23)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWindowsStyleCall24)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsStyleCall25)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsStyleCall26)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsStyleCall27)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsStyleCall28)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWindowsStyleCall29)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWindowsStyle : public QWindowsStyle {
public:
  using QWindowsStyle::QWindowsStyle;
  void *taken[30] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN6QStyle6polishEP12QApplication")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN6QStyle8unpolishEP12QApplication")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN6QStyle6polishEP7QWidget")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN6QStyle8unpolishEP7QWidget")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN6QStyle6polishER8QPalette")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle13drawPrimitiveENS_16PrimitiveElementEPK12QStyleOptionP8QPainterPK7QWidget")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle11drawControlENS_14ControlElementEPK12QStyleOptionP8QPainterPK7QWidget")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle14subElementRectENS_10SubElementEPK12QStyleOptionPK7QWidget")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle18drawComplexControlENS_14ComplexControlEPK19QStyleOptionComplexP8QPainterPK7QWidget")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle16sizeFromContentsENS_12ContentsTypeEPK12QStyleOptionRK5QSizePK7QWidget")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle11pixelMetricENS_11PixelMetricEPK12QStyleOptionPK7QWidget")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle9styleHintENS_9StyleHintEPK12QStyleOptionPK7QWidgetP16QStyleHintReturn")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle14standardPixmapENS_14StandardPixmapEPK12QStyleOptionPK7QWidget")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZNK6QStyle12standardIconENS_14StandardPixmapEPK12QStyleOptionPK7QWidget")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(style_windows)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(style_windows)
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK6QStyle21hitTestComplexControlENS_14ComplexControlEPK19QStyleOptionComplexRK6QPointPK7QWidget")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle14subControlRectENS_14ComplexControlEPK19QStyleOptionComplexNS_10SubControlEPK7QWidget")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle19generatedIconPixmapEN5QIcon4ModeERK7QPixmapPK12QStyleOption")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle13layoutSpacingEN11QSizePolicy11ControlTypeES1_N2Qt11OrientationEPK12QStyleOptionPK7QWidget")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle12itemTextRectERK12QFontMetricsRK5QRectibRK7QString")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle14itemPixmapRectERK5QRectiRK7QPixmap")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS5_9ColorRoleE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle14drawItemPixmapEP8QPainterRK5QRectiRK7QPixmap")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QStyle15standardPaletteEv")) {
      taken[23] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::polish(QApplication *a0)
  void polish(QApplication *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowsStyleCall0 call = reinterpret_cast<CuteQWindowsStyleCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWindowsStyle::polish(a0);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::unpolish(QApplication *a0)
  void unpolish(QApplication *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowsStyleCall1 call = reinterpret_cast<CuteQWindowsStyleCall1>(taken[1]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWindowsStyle::unpolish(a0);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::polish(QWidget *a0)
  void polish(QWidget *a0) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWindowsStyleCall2 call = reinterpret_cast<CuteQWindowsStyleCall2>(taken[2]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWindowsStyle::polish(a0);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::unpolish(QWidget *a0)
  void unpolish(QWidget *a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWindowsStyleCall3 call = reinterpret_cast<CuteQWindowsStyleCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QWindowsStyle::unpolish(a0);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::polish(QPalette &a0)
  void polish(QPalette &a0) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWindowsStyleCall4 call = reinterpret_cast<CuteQWindowsStyleCall4>(taken[4]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QWindowsStyle::polish(a0);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::drawPrimitive(PrimitiveElement pe, const
  //      QStyleOption *opt, QPainter *p, const QWidget *w) const
  void drawPrimitive(
      QStyle::PrimitiveElement pe,
      const QStyleOption *opt,
      QPainter *p,
      const QWidget *w) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQWindowsStyleCall5 call = reinterpret_cast<CuteQWindowsStyleCall5>(taken[5]);
      call(this, static_cast<int>(pe), opt, p, w, &handled);
      if (handled) return;
    }
    QWindowsStyle::drawPrimitive(pe, opt, p, w);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::drawControl(ControlElement element, const
  //      QStyleOption *opt, QPainter *p, const QWidget *w) const
  void drawControl(
      QStyle::ControlElement element,
      const QStyleOption *opt,
      QPainter *p,
      const QWidget *w) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQWindowsStyleCall6 call = reinterpret_cast<CuteQWindowsStyleCall6>(taken[6]);
      call(this, static_cast<int>(element), opt, p, w, &handled);
      if (handled) return;
    }
    QWindowsStyle::drawControl(element, opt, p, w);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  QRect QWindowsStyle::subElementRect(SubElement r, const QStyleOption
  //      *opt, const QWidget *widget) const
  QRect subElementRect(
      QStyle::SubElement r,
      const QStyleOption *opt,
      const QWidget *widget) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQWindowsStyleCall7 call = reinterpret_cast<CuteQWindowsStyleCall7>(taken[7]);
      const QRect * given = call(this, static_cast<int>(r), opt, widget, &handled);
      if (handled && given) return *given;
    }
    return QWindowsStyle::subElementRect(r, opt, widget);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  void QWindowsStyle::drawComplexControl(ComplexControl cc, const
  //      QStyleOptionComplex *opt, QPainter *p, const QWidget *w) const
  void drawComplexControl(
      QStyle::ComplexControl cc,
      const QStyleOptionComplex *opt,
      QPainter *p,
      const QWidget *w) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQWindowsStyleCall8 call = reinterpret_cast<CuteQWindowsStyleCall8>(taken[8]);
      call(this, static_cast<int>(cc), opt, p, w, &handled);
      if (handled) return;
    }
    QWindowsStyle::drawComplexControl(cc, opt, p, w);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  QSize QWindowsStyle::sizeFromContents(ContentsType ct, const
  //      QStyleOption *opt, const QSize &contentsSize, const QWidget
  //      *widget) const
  QSize sizeFromContents(
      QStyle::ContentsType ct,
      const QStyleOption *opt,
      const QSize &contentsSize,
      const QWidget *widget) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQWindowsStyleCall9 call = reinterpret_cast<CuteQWindowsStyleCall9>(taken[9]);
      const QSize * given = call(this, static_cast<int>(ct), opt, &contentsSize, widget, &handled);
      if (handled && given) return *given;
    }
    return QWindowsStyle::sizeFromContents(ct, opt, contentsSize, widget);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  int QWindowsStyle::pixelMetric(PixelMetric pm, const QStyleOption
  //      *option, const QWidget *widget) const
  int pixelMetric(
      QStyle::PixelMetric pm,
      const QStyleOption *option,
      const QWidget *widget) const override {
    if (taken[10]) {
      int handled = 0;
      CuteQWindowsStyleCall10 call = reinterpret_cast<CuteQWindowsStyleCall10>(taken[10]);
      int given = call(this, static_cast<int>(pm), option, widget, &handled);
      if (handled) return given;
    }
    return QWindowsStyle::pixelMetric(pm, option, widget);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  int QWindowsStyle::styleHint(StyleHint hint, const QStyleOption *opt,
  //      const QWidget *widget, QStyleHintReturn *returnData) const
  int styleHint(
      QStyle::StyleHint hint,
      const QStyleOption *opt,
      const QWidget *widget,
      QStyleHintReturn *returnData) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQWindowsStyleCall11 call = reinterpret_cast<CuteQWindowsStyleCall11>(taken[11]);
      int given = call(this, static_cast<int>(hint), opt, widget, returnData, &handled);
      if (handled) return given;
    }
    return QWindowsStyle::styleHint(hint, opt, widget, returnData);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  QPixmap QWindowsStyle::standardPixmap(StandardPixmap standardPixmap,
  //      const QStyleOption *opt, const QWidget *widget) const
  QPixmap standardPixmap(
      QStyle::StandardPixmap standardPixmap,
      const QStyleOption *opt,
      const QWidget *widget) const override {
    if (taken[12]) {
      int handled = 0;
      CuteQWindowsStyleCall12 call = reinterpret_cast<CuteQWindowsStyleCall12>(taken[12]);
      const QPixmap * given = call(this, static_cast<int>(standardPixmap), opt, widget, &handled);
      if (handled && given) return *given;
    }
    return QWindowsStyle::standardPixmap(standardPixmap, opt, widget);
  }
#endif  // QT_CONFIG(style_windows)

#if QT_CONFIG(style_windows)
  //  QIcon QWindowsStyle::standardIcon(StandardPixmap standardIcon, const
  //      QStyleOption *option, const QWidget *widget) const
  QIcon standardIcon(
      QStyle::StandardPixmap standardIcon,
      const QStyleOption *option,
      const QWidget *widget) const override {
    if (taken[13]) {
      int handled = 0;
      CuteQWindowsStyleCall13 call = reinterpret_cast<CuteQWindowsStyleCall13>(taken[13]);
      const QIcon * given = call(this, static_cast<int>(standardIcon), option, widget, &handled);
      if (handled && given) return *given;
    }
    return QWindowsStyle::standardIcon(standardIcon, option, widget);
  }
#endif  // QT_CONFIG(style_windows)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(style_windows)
  //  bool QWindowsStyle::eventFilter(QObject *o, QEvent *e)
  bool eventFilter(QObject *o, QEvent *e) override {
    if (taken[14]) {
      int handled = 0;
      CuteQWindowsStyleCall14 call = reinterpret_cast<CuteQWindowsStyleCall14>(taken[14]);
      bool given = call(this, o, e, &handled);
      if (handled) return given;
    }
    return QWindowsStyle::eventFilter(o, e);
  }
#endif  // QT_CONFIG(style_windows)
#endif  // !defined(QT_NO_QOBJECT)

  //  SubControl QCommonStyle::hitTestComplexControl(ComplexControl cc,
  //      const QStyleOptionComplex *opt, const QPoint &pt, const QWidget
  //      *w) const
  QStyle::SubControl hitTestComplexControl(
      QStyle::ComplexControl cc,
      const QStyleOptionComplex *opt,
      const QPoint &pt,
      const QWidget *w) const override {
    if (taken[15]) {
      int handled = 0;
      CuteQWindowsStyleCall15 call = reinterpret_cast<CuteQWindowsStyleCall15>(taken[15]);
      int given = call(this, static_cast<int>(cc), opt, &pt, w, &handled);
      if (handled) return static_cast<QStyle::SubControl>(given);
    }
    return QCommonStyle::hitTestComplexControl(cc, opt, pt, w);
  }

  //  QRect QCommonStyle::subControlRect(ComplexControl cc, const
  //      QStyleOptionComplex *opt, SubControl sc, const QWidget *w) const
  QRect subControlRect(
      QStyle::ComplexControl cc,
      const QStyleOptionComplex *opt,
      QStyle::SubControl sc,
      const QWidget *w) const override {
    if (taken[16]) {
      int handled = 0;
      CuteQWindowsStyleCall16 call = reinterpret_cast<CuteQWindowsStyleCall16>(taken[16]);
      const QRect * given = call(this, static_cast<int>(cc), opt, static_cast<int>(sc), w, &handled);
      if (handled && given) return *given;
    }
    return QCommonStyle::subControlRect(cc, opt, sc, w);
  }

  //  QPixmap QCommonStyle::generatedIconPixmap(QIcon::Mode iconMode, const
  //      QPixmap &pixmap, const QStyleOption *opt) const
  QPixmap generatedIconPixmap(
      QIcon::Mode iconMode,
      const QPixmap &pixmap,
      const QStyleOption *opt) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQWindowsStyleCall17 call = reinterpret_cast<CuteQWindowsStyleCall17>(taken[17]);
      const QPixmap * given = call(this, static_cast<int>(iconMode), &pixmap, opt, &handled);
      if (handled && given) return *given;
    }
    return QCommonStyle::generatedIconPixmap(iconMode, pixmap, opt);
  }

  //  int QCommonStyle::layoutSpacing(QSizePolicy::ControlType control1,
  //      QSizePolicy::ControlType control2, Qt::Orientation orientation,
  //      const QStyleOption *option, const QWidget *widget) const
  int layoutSpacing(
      QSizePolicy::ControlType control1,
      QSizePolicy::ControlType control2,
      Qt::Orientation orientation,
      const QStyleOption *option,
      const QWidget *widget) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQWindowsStyleCall18 call = reinterpret_cast<CuteQWindowsStyleCall18>(taken[18]);
      int given = call(this, static_cast<int>(control1), static_cast<int>(control2), static_cast<int>(orientation), option, widget, &handled);
      if (handled) return given;
    }
    return QCommonStyle::layoutSpacing(control1, control2, orientation, option, widget);
  }

  //  QRect QStyle::itemTextRect(const QFontMetrics &fm, const QRect &r,
  //      int flags, bool enabled, const QString &text) const
  QRect itemTextRect(
      const QFontMetrics &fm,
      const QRect &r,
      int flags,
      bool enabled,
      const QString &text) const override {
    if (taken[19]) {
      int handled = 0;
      CuteQWindowsStyleCall19 call = reinterpret_cast<CuteQWindowsStyleCall19>(taken[19]);
      const QRect * given = call(this, &fm, &r, flags, enabled, &text, &handled);
      if (handled && given) return *given;
    }
    return QStyle::itemTextRect(fm, r, flags, enabled, text);
  }

  //  QRect QStyle::itemPixmapRect(const QRect &r, int flags, const QPixmap
  //      &pixmap) const
  QRect itemPixmapRect(
      const QRect &r,
      int flags,
      const QPixmap &pixmap) const override {
    if (taken[20]) {
      int handled = 0;
      CuteQWindowsStyleCall20 call = reinterpret_cast<CuteQWindowsStyleCall20>(taken[20]);
      const QRect * given = call(this, &r, flags, &pixmap, &handled);
      if (handled && given) return *given;
    }
    return QStyle::itemPixmapRect(r, flags, pixmap);
  }

  //  void QStyle::drawItemText(QPainter *painter, const QRect &rect, int
  //      flags, const QPalette &pal, bool enabled, const QString &text,
  //      QPalette::ColorRole textRole) const
  void drawItemText(
      QPainter *painter,
      const QRect &rect,
      int flags,
      const QPalette &pal,
      bool enabled,
      const QString &text,
      QPalette::ColorRole textRole) const override {
    if (taken[21]) {
      int handled = 0;
      CuteQWindowsStyleCall21 call = reinterpret_cast<CuteQWindowsStyleCall21>(taken[21]);
      call(this, painter, &rect, flags, &pal, enabled, &text, static_cast<int>(textRole), &handled);
      if (handled) return;
    }
    QStyle::drawItemText(painter, rect, flags, pal, enabled, text, textRole);
  }

  //  void QStyle::drawItemPixmap(QPainter *painter, const QRect &rect, int
  //      alignment, const QPixmap &pixmap) const
  void drawItemPixmap(
      QPainter *painter,
      const QRect &rect,
      int alignment,
      const QPixmap &pixmap) const override {
    if (taken[22]) {
      int handled = 0;
      CuteQWindowsStyleCall22 call = reinterpret_cast<CuteQWindowsStyleCall22>(taken[22]);
      call(this, painter, &rect, alignment, &pixmap, &handled);
      if (handled) return;
    }
    QStyle::drawItemPixmap(painter, rect, alignment, pixmap);
  }

  //  QPalette QStyle::standardPalette() const
  QPalette standardPalette() const override {
    if (taken[23]) {
      int handled = 0;
      CuteQWindowsStyleCall23 call = reinterpret_cast<CuteQWindowsStyleCall23>(taken[23]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QStyle::standardPalette();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQWindowsStyleCall24 call = reinterpret_cast<CuteQWindowsStyleCall24>(taken[24]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQWindowsStyleCall25 call = reinterpret_cast<CuteQWindowsStyleCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[26]) {
      int handled = 0;
      CuteQWindowsStyleCall26 call = reinterpret_cast<CuteQWindowsStyleCall26>(taken[26]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[27]) {
      int handled = 0;
      CuteQWindowsStyleCall27 call = reinterpret_cast<CuteQWindowsStyleCall27>(taken[27]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[28]) {
      int handled = 0;
      CuteQWindowsStyleCall28 call = reinterpret_cast<CuteQWindowsStyleCall28>(taken[28]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[29]) {
      int handled = 0;
      CuteQWindowsStyleCall29 call = reinterpret_cast<CuteQWindowsStyleCall29>(taken[29]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QWindowsStyle::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QWindowsStyle::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWindowsStyle::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QWindowsStyle10metaObjectEv(
    const QWindowsStyle *self) {
  return self->metaObject();
}

//  void *QWindowsStyle::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QWindowsStyle11qt_metacastEPKc(
    QWindowsStyle *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWindowsStyle::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QWindowsStyle11qt_metacallEN11QMetaObject4CallEiPPv(
    QWindowsStyle *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWindowsStyle::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QWindowsStyle2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWindowsStyle::tr(s, c, n));
}

//  QWindowsStyle::QWindowsStyle()
extern "C" Q_DECL_EXPORT
QWindowsStyle *ritual_ZN13QWindowsStyleC1Ev() {
  return new CuteQWindowsStyle();
}

//  QWindowsStyle::~QWindowsStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyleD1Ev(QWindowsStyle *self) {
  delete self;
}

//  void QWindowsStyle::polish(QApplication *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyle6polishEP12QApplication(
    QWindowsStyle *self,
    QApplication *a0) {
  self->polish(a0);
}

//  void QWindowsStyle::unpolish(QApplication *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyle8unpolishEP12QApplication(
    QWindowsStyle *self,
    QApplication *a0) {
  self->unpolish(a0);
}

//  void QWindowsStyle::polish(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyle6polishEP7QWidget(
    QWindowsStyle *self,
    QWidget *a0) {
  self->polish(a0);
}

//  void QWindowsStyle::unpolish(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyle8unpolishEP7QWidget(
    QWindowsStyle *self,
    QWidget *a0) {
  self->unpolish(a0);
}

//  void QWindowsStyle::polish(QPalette &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWindowsStyle6polishER8QPalette(
    QWindowsStyle *self,
    QPalette *a0) {
  self->polish(*a0);
}

//  void QWindowsStyle::drawPrimitive(PrimitiveElement pe, const QStyleOption
//      *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QWindowsStyle13drawPrimitiveEN6QStyle16PrimitiveElementEPK12QStyleOptionP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::PrimitiveElement pe,
    const QStyleOption *opt,
    QPainter *p,
    const QWidget *w) {
  self->drawPrimitive(pe, opt, p, w);
}

//  void QWindowsStyle::drawControl(ControlElement element, const
//      QStyleOption *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QWindowsStyle11drawControlEN6QStyle14ControlElementEPK12QStyleOptionP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::ControlElement element,
    const QStyleOption *opt,
    QPainter *p,
    const QWidget *w) {
  self->drawControl(element, opt, p, w);
}

//  QRect QWindowsStyle::subElementRect(SubElement r, const QStyleOption
//      *opt, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK13QWindowsStyle14subElementRectEN6QStyle10SubElementEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::SubElement r,
    const QStyleOption *opt,
    const QWidget *widget) {
  return new QRect(self->subElementRect(r, opt, widget));
}

//  void QWindowsStyle::drawComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QWindowsStyle18drawComplexControlEN6QStyle14ComplexControlEPK19QStyleOptionComplexP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::ComplexControl cc,
    const QStyleOptionComplex *opt,
    QPainter *p,
    const QWidget *w) {
  self->drawComplexControl(cc, opt, p, w);
}

//  QSize QWindowsStyle::sizeFromContents(ContentsType ct, const QStyleOption
//      *opt, const QSize &contentsSize, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QWindowsStyle16sizeFromContentsEN6QStyle12ContentsTypeEPK12QStyleOptionRK5QSizePK7QWidget(
    const QWindowsStyle *self,
    QStyle::ContentsType ct,
    const QStyleOption *opt,
    const QSize *contentsSize,
    const QWidget *widget) {
  return new QSize(self->sizeFromContents(ct, opt, *contentsSize, widget));
}

//  int QWindowsStyle::pixelMetric(PixelMetric pm, const QStyleOption
//      *option, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QWindowsStyle11pixelMetricEN6QStyle11PixelMetricEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::PixelMetric pm,
    const QStyleOption *option,
    const QWidget *widget) {
  return self->pixelMetric(pm, option, widget);
}

//  int QWindowsStyle::styleHint(StyleHint hint, const QStyleOption *opt,
//      const QWidget *widget, QStyleHintReturn *returnData) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QWindowsStyle9styleHintEN6QStyle9StyleHintEPK12QStyleOptionPK7QWidgetP16QStyleHintReturn(
    const QWindowsStyle *self,
    QStyle::StyleHint hint,
    const QStyleOption *opt,
    const QWidget *widget,
    QStyleHintReturn *returnData) {
  return self->styleHint(hint, opt, widget, returnData);
}

//  QPixmap QWindowsStyle::standardPixmap(StandardPixmap standardPixmap,
//      const QStyleOption *opt, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK13QWindowsStyle14standardPixmapEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::StandardPixmap standardPixmap,
    const QStyleOption *opt,
    const QWidget *widget) {
  return new QPixmap(self->standardPixmap(standardPixmap, opt, widget));
}

//  QIcon QWindowsStyle::standardIcon(StandardPixmap standardIcon, const
//      QStyleOption *option, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK13QWindowsStyle12standardIconEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::StandardPixmap standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(self->standardIcon(standardIcon, option, widget));
}

//  bool QWindowsStyle::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QWindowsStyle11eventFilterEP7QObjectP6QEvent(
    QWindowsStyle *self,
    QObject *o,
    QEvent *e) {
  return self->eventFilter(o, e);
}

//  QWindowsStyle::QWindowsStyle(QWindowsStylePrivate &dd)
extern "C" Q_DECL_EXPORT
QWindowsStyle *ritual_ZN13QWindowsStyleC1ER20QWindowsStylePrivate(
    QWindowsStylePrivate *dd) {
  return new CuteQWindowsStyle(*dd);
}

//  QWindowsStylePrivate *QWindowsStyle::d_func()
extern "C" Q_DECL_EXPORT
QWindowsStylePrivate *ritual_ZN13QWindowsStyle6d_funcEv(
    QWindowsStyle *self) {
  return self->d_func();
}

//  const QWindowsStylePrivate *QWindowsStyle::d_func() const
extern "C" Q_DECL_EXPORT
const QWindowsStylePrivate *ritual_ZNK13QWindowsStyle6d_funcEv(
    const QWindowsStyle *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQWindowsStyle, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowsStyle(
    QWindowsStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowsStyle *>(self)->take(key, call);
}

//  the method list moc wrote for QWindowsStyle, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWindowsStyle() {
  return &QWindowsStyle::staticMetaObject;
}

//  void QWindowsStyle::polish(QApplication *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWindowsStyle6polishEP12QApplication(
    QWindowsStyle *self,
    QApplication *a0) {
  self->QWindowsStyle::polish(a0);
}

//  void QWindowsStyle::unpolish(QApplication *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWindowsStyle8unpolishEP12QApplication(
    QWindowsStyle *self,
    QApplication *a0) {
  self->QWindowsStyle::unpolish(a0);
}

//  void QWindowsStyle::polish(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWindowsStyle6polishEP7QWidget(
    QWindowsStyle *self,
    QWidget *a0) {
  self->QWindowsStyle::polish(a0);
}

//  void QWindowsStyle::unpolish(QWidget *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWindowsStyle8unpolishEP7QWidget(
    QWindowsStyle *self,
    QWidget *a0) {
  self->QWindowsStyle::unpolish(a0);
}

//  void QWindowsStyle::drawPrimitive(PrimitiveElement pe, const QStyleOption
//      *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QWindowsStyle13drawPrimitiveEN6QStyle16PrimitiveElementEPK12QStyleOptionP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::PrimitiveElement pe,
    const QStyleOption *opt,
    QPainter *p,
    const QWidget *w) {
  self->QWindowsStyle::drawPrimitive(pe, opt, p, w);
}

//  void QWindowsStyle::drawControl(ControlElement element, const
//      QStyleOption *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QWindowsStyle11drawControlEN6QStyle14ControlElementEPK12QStyleOptionP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::ControlElement element,
    const QStyleOption *opt,
    QPainter *p,
    const QWidget *w) {
  self->QWindowsStyle::drawControl(element, opt, p, w);
}

//  QRect QWindowsStyle::subElementRect(SubElement r, const QStyleOption
//      *opt, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK13QWindowsStyle14subElementRectEN6QStyle10SubElementEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::SubElement r,
    const QStyleOption *opt,
    const QWidget *widget) {
  return new QRect(self->QWindowsStyle::subElementRect(r, opt, widget));
}

//  void QWindowsStyle::drawComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, QPainter *p, const QWidget *w) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QWindowsStyle18drawComplexControlEN6QStyle14ComplexControlEPK19QStyleOptionComplexP8QPainterPK7QWidget(
    const QWindowsStyle *self,
    QStyle::ComplexControl cc,
    const QStyleOptionComplex *opt,
    QPainter *p,
    const QWidget *w) {
  self->QWindowsStyle::drawComplexControl(cc, opt, p, w);
}

//  QSize QWindowsStyle::sizeFromContents(ContentsType ct, const QStyleOption
//      *opt, const QSize &contentsSize, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QWindowsStyle16sizeFromContentsEN6QStyle12ContentsTypeEPK12QStyleOptionRK5QSizePK7QWidget(
    const QWindowsStyle *self,
    QStyle::ContentsType ct,
    const QStyleOption *opt,
    const QSize *contentsSize,
    const QWidget *widget) {
  return new QSize(
      self->QWindowsStyle::sizeFromContents(
          ct,
          opt,
          *contentsSize,
          widget));
}

//  int QWindowsStyle::pixelMetric(PixelMetric pm, const QStyleOption
//      *option, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QWindowsStyle11pixelMetricEN6QStyle11PixelMetricEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::PixelMetric pm,
    const QStyleOption *option,
    const QWidget *widget) {
  return self->QWindowsStyle::pixelMetric(pm, option, widget);
}

//  int QWindowsStyle::styleHint(StyleHint hint, const QStyleOption *opt,
//      const QWidget *widget, QStyleHintReturn *returnData) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QWindowsStyle9styleHintEN6QStyle9StyleHintEPK12QStyleOptionPK7QWidgetP16QStyleHintReturn(
    const QWindowsStyle *self,
    QStyle::StyleHint hint,
    const QStyleOption *opt,
    const QWidget *widget,
    QStyleHintReturn *returnData) {
  return self->QWindowsStyle::styleHint(hint, opt, widget, returnData);
}

//  QPixmap QWindowsStyle::standardPixmap(StandardPixmap standardPixmap,
//      const QStyleOption *opt, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZNK13QWindowsStyle14standardPixmapEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::StandardPixmap standardPixmap,
    const QStyleOption *opt,
    const QWidget *widget) {
  return new QPixmap(
      self->QWindowsStyle::standardPixmap(
          standardPixmap,
          opt,
          widget));
}

//  QIcon QWindowsStyle::standardIcon(StandardPixmap standardIcon, const
//      QStyleOption *option, const QWidget *widget) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK13QWindowsStyle12standardIconEN6QStyle14StandardPixmapEPK12QStyleOptionPK7QWidget(
    const QWindowsStyle *self,
    QStyle::StandardPixmap standardIcon,
    const QStyleOption *option,
    const QWidget *widget) {
  return new QIcon(
      self->QWindowsStyle::standardIcon(
          standardIcon,
          option,
          widget));
}

//  bool QWindowsStyle::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QWindowsStyle11eventFilterEP7QObjectP6QEvent(
    QWindowsStyle *self,
    QObject *o,
    QEvent *e) {
  return static_cast<OwnQWindowsStyle *>(self)->OwnQWindowsStyle::eventFilter(
      o,
      e);
}

#endif  // QT_CONFIG(style_windows)
#endif  // QT_CONFIG(style_windows)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)

//  void QWindowsStyle::polish(QPalette &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWindowsStyle6polishER8QPalette(
    QWindowsStyle *self,
    QPalette *a0) {
  self->QWindowsStyle::polish(*a0);
}

#endif  // QT_CONFIG(style_windows)
#endif  // QT_CONFIG(style_windows)
