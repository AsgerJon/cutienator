//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickmacstyle_mac_p.h,
//  Qt 6.12.0, as the Qt of macOS installs it. Edited from the
//  file the generator wrote, which gave the class a Cute class and
//  rituals for its constructor and 'tr'. Kept as it is when the
//  generator runs again.
//  Qt does not export this class: only its virtual functions are called,
//  through the object, and its inline functions. Not written: the
//  constructor, 'create', 'tr'.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickmacstyle_mac_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmargins.h>
#include <QtGui/qfont.h>
#include <QtGui/qpixmap.h>
#include <QtGui/qpalette.h>
#include <QtGui/qicon.h>
#include <QtGui/qpainter.h>

//  const QMetaObject *QQC2::QMacStyle::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK4QQC29QMacStyle10metaObjectEv(
    const QQC2::QMacStyle *self) {
  return self->metaObject();
}

//  QQC2::QMacStyle::~QMacStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC29QMacStyleD1Ev(
    QQC2::QMacStyle *self) {
  delete self;
}

//  QQC2::QMacStylePrivate *QQC2::QMacStyle::d_func()
extern "C" Q_DECL_EXPORT
QQC2::QMacStylePrivate *ritual_ZN4QQC29QMacStyle6d_funcEv(QQC2::QMacStyle *self) {
  return self->d_func();
}

//  const QQC2::QMacStylePrivate *QQC2::QMacStyle::d_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QMacStylePrivate *ritual_ZNK4QQC29QMacStyle6d_funcEv(
    const QQC2::QMacStyle *self) {
  return self->d_func();
}

//  void QQC2::QMacStyle::drawPrimitive(PrimitiveElement pe, const
//      QStyleOption *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC29QMacStyle13drawPrimitiveENS_6QStyle16PrimitiveElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::PrimitiveElement pe,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->drawPrimitive(pe, opt, p);
}

//  void QQC2::QMacStyle::drawControl(ControlElement element, const
//      QStyleOption *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC29QMacStyle11drawControlENS_6QStyle14ControlElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ControlElement element,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->drawControl(element, opt, p);
}

//  void QQC2::QMacStyle::drawComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC29QMacStyle18drawComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QPainter *p) {
  self->drawComplexControl(cc, opt, p);
}

//  QRect QQC2::QMacStyle::subElementRect(SubElement r, const QStyleOption
//      *opt) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC29QMacStyle14subElementRectENS_6QStyle10SubElementEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::SubElement r,
    const QQC2::QStyleOption *opt) {
  return new QRect(self->subElementRect(r, opt));
}

//  QRect QQC2::QMacStyle::subControlRect(ComplexControl cc, const
//      QStyleOptionComplex *opt, SubControl sc) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK4QQC29QMacStyle14subControlRectENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexENS1_10SubControlE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QQC2::QStyle::SubControl sc) {
  return new QRect(self->subControlRect(cc, opt, sc));
}

//  SubControl QQC2::QMacStyle::hitTestComplexControl(ComplexControl cc,
//      const QStyleOptionComplex *opt, const QPoint &pt) const
extern "C" Q_DECL_EXPORT
QQC2::QStyle::SubControl ritual_ZNK4QQC29QMacStyle21hitTestComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QPoint *pt) {
  return self->hitTestComplexControl(cc, opt, *pt);
}

//  QSize QQC2::QMacStyle::sizeFromContents(ContentsType ct, const
//      QStyleOption *opt, const QSize &contentsSize) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK4QQC29QMacStyle16sizeFromContentsENS_6QStyle12ContentsTypeEPKNS_12QStyleOptionERK5QSize(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ContentsType ct,
    const QQC2::QStyleOption *opt,
    const QSize *contentsSize) {
  return new QSize(
      self->sizeFromContents(
          ct,
          opt,
          *contentsSize));
}

//  QFont QQC2::QMacStyle::font(ControlElement element, const QQC2::QStyle::State
//      state) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK4QQC29QMacStyle4fontENS_6QStyle14ControlElementE6QFlagsINS1_9StateFlagEE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ControlElement element,
    int state) {
  return new QFont(
      self->font(
          element,
          QFlags<QQC2::QStyle::StateFlag>::fromInt(state)));
}

//  QMargins QQC2::QMacStyle::ninePatchMargins(ComplexControl cc, const
//      QStyleOptionComplex *opt, const QSize &imageSize) const
extern "C" Q_DECL_EXPORT
QMargins *ritual_ZNK4QQC29QMacStyle16ninePatchMarginsENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK5QSize(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QSize *imageSize) {
  return new QMargins(
      self->ninePatchMargins(
          cc,
          opt,
          *imageSize));
}

//  int QQC2::QMacStyle::pixelMetric(PixelMetric pm, const QStyleOption *opt)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK4QQC29QMacStyle11pixelMetricENS_6QStyle11PixelMetricEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::PixelMetric pm,
    const QQC2::QStyleOption *opt) {
  return self->pixelMetric(pm, opt);
}

//  int QQC2::QMacStyle::styleHint(StyleHint sh, const QStyleOption *opt,
//      QStyleHintReturn *shret) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK4QQC29QMacStyle9styleHintENS_6QStyle9StyleHintEPKNS_12QStyleOptionEPNS_16QStyleHintReturnE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StyleHint sh,
    const QQC2::QStyleOption *opt,
    QQC2::QStyleHintReturn *shret) {
  return self->styleHint(sh, opt, shret);
}

//  QPixmap QQC2::QMacStyle::standardPixmap(StandardPixmap sp, const
//      QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK4QQC29QMacStyle14standardPixmapENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StandardPixmap sp,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(self->standardPixmap(sp, opt));
}

//  QPixmap QQC2::QMacStyle::generatedIconPixmap(QIcon::Mode iconMode, const
//      QPixmap &pixmap, const QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK4QQC29QMacStyle19generatedIconPixmapEN5QIcon4ModeERK7QPixmapPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QIcon::Mode iconMode,
    const QPixmap *pixmap,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(
      self->generatedIconPixmap(
          iconMode,
          *pixmap,
          opt));
}

//  void QQC2::QMacStyle::drawItemText(QPainter *p, const QRect &r, int
//      flags, const QPalette &pal, bool enabled, const QString &text,
//      QPalette::ColorRole textRole) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC29QMacStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE(
    const QQC2::QMacStyle *self,
    QPainter *p,
    const QRect *r,
    int flags,
    const QPalette *pal,
    bool enabled,
    const QString *text,
    QPalette::ColorRole textRole) {
  self->drawItemText(
      p,
      *r,
      flags,
      *pal,
      enabled,
      *text,
      textRole);
}

//  QIcon QQC2::QMacStyle::standardIcon(StandardPixmap standardIcon, const
//      QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK4QQC29QMacStyle12standardIconENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StandardPixmap standardIcon,
    const QQC2::QStyleOption *opt) {
  return new QIcon(self->standardIcon(standardIcon, opt));
}

//  void QQC2::QMacStyle::handleThemeChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC29QMacStyle17handleThemeChangeEv(
    QQC2::QMacStyle *self) {
  self->handleThemeChange();
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS)
#include <QtCore/qstring.h>
#include <QtGui/qfontmetrics.h>
#include <cstring>

//  A QQC2::QMacStyle that Python can take functions over in. Every QQC2::QMacStyle
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQC2_QMacStyleCall0)(const void *, int, const QQC2::QStyleOption *, QPainter *, int *);
typedef void (*CuteQQC2_QMacStyleCall1)(const void *, int, const QQC2::QStyleOption *, QPainter *, int *);
typedef void (*CuteQQC2_QMacStyleCall2)(const void *, int, const QQC2::QStyleOptionComplex *, QPainter *, int *);
typedef const QRect * (*CuteQQC2_QMacStyleCall3)(const void *, int, const QQC2::QStyleOption *, int *);
typedef const QRect * (*CuteQQC2_QMacStyleCall4)(const void *, int, const QQC2::QStyleOptionComplex *, int, int *);
typedef int (*CuteQQC2_QMacStyleCall5)(const void *, int, const QQC2::QStyleOptionComplex *, const QPoint *, int *);
typedef const QSize * (*CuteQQC2_QMacStyleCall6)(const void *, int, const QQC2::QStyleOption *, const QSize *, int *);
typedef const QFont * (*CuteQQC2_QMacStyleCall7)(const void *, int, int, int *);
typedef const QMargins * (*CuteQQC2_QMacStyleCall8)(const void *, int, const QQC2::QStyleOptionComplex *, const QSize *, int *);
typedef int (*CuteQQC2_QMacStyleCall9)(const void *, int, const QQC2::QStyleOption *, int *);
typedef int (*CuteQQC2_QMacStyleCall10)(const void *, int, const QQC2::QStyleOption *, QQC2::QStyleHintReturn *, int *);
typedef const QPixmap * (*CuteQQC2_QMacStyleCall11)(const void *, int, const QQC2::QStyleOption *, int *);
typedef const QIcon * (*CuteQQC2_QMacStyleCall14)(const void *, int, const QQC2::QStyleOption *, int *);
typedef void (*CuteQQC2_QMacStyleCall15)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQC2_QMacStyleCall36)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQC2_QMacStyleCall37)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QMacStyleCall38)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QMacStyleCall39)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QMacStyleCall40)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QMacStyleCall41)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQC2_QMacStyleCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQC2_QMacStyle : public QQC2::QMacStyle {
public:
  using QQC2::QMacStyle::QMacStyle;
  void *taken[43] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle13drawPrimitiveENS_6QStyle16PrimitiveElementEPKNS_12QStyleOptionEP8QPainter")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle11drawControlENS_6QStyle14ControlElementEPKNS_12QStyleOptionEP8QPainter")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle18drawComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle14subElementRectENS_6QStyle10SubElementEPKNS_12QStyleOptionE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle14subControlRectENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexENS1_10SubControlE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle21hitTestComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle16sizeFromContentsENS_6QStyle12ContentsTypeEPKNS_12QStyleOptionERK5QSize")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle4fontENS_6QStyle14ControlElementE6QFlagsINS1_9StateFlagEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle16ninePatchMarginsENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK5QSize")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle11pixelMetricENS_6QStyle11PixelMetricEPKNS_12QStyleOptionE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle9styleHintENS_6QStyle9StyleHintEPKNS_12QStyleOptionEPNS_16QStyleHintReturnE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle14standardPixmapENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK4QQC29QMacStyle12standardIconENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN4QQC29QMacStyle17handleThemeChangeEv")) {
      taken[15] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQC2::QMacStyle::drawPrimitive(PrimitiveElement pe, const
  //      QStyleOption *opt, QPainter *p) const
  void drawPrimitive(
      QStyle::PrimitiveElement pe,
      const QQC2::QStyleOption *opt,
      QPainter *p) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall0 call = reinterpret_cast<CuteQQC2_QMacStyleCall0>(taken[0]);
      call(this, static_cast<int>(pe), opt, p, &handled);
      if (handled) return;
    }
    QQC2::QMacStyle::drawPrimitive(pe, opt, p);
  }

  //  void QQC2::QMacStyle::drawControl(ControlElement element, const
  //      QStyleOption *opt, QPainter *p) const
  void drawControl(
      QStyle::ControlElement element,
      const QQC2::QStyleOption *opt,
      QPainter *p) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall1 call = reinterpret_cast<CuteQQC2_QMacStyleCall1>(taken[1]);
      call(this, static_cast<int>(element), opt, p, &handled);
      if (handled) return;
    }
    QQC2::QMacStyle::drawControl(element, opt, p);
  }

  //  void QQC2::QMacStyle::drawComplexControl(ComplexControl cc, const
  //      QStyleOptionComplex *opt, QPainter *p) const
  void drawComplexControl(
      QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      QPainter *p) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall2 call = reinterpret_cast<CuteQQC2_QMacStyleCall2>(taken[2]);
      call(this, static_cast<int>(cc), opt, p, &handled);
      if (handled) return;
    }
    QQC2::QMacStyle::drawComplexControl(cc, opt, p);
  }

  //  QRect QQC2::QMacStyle::subElementRect(SubElement r, const
  //      QStyleOption *opt) const
  QRect subElementRect(
      QStyle::SubElement r,
      const QQC2::QStyleOption *opt) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall3 call = reinterpret_cast<CuteQQC2_QMacStyleCall3>(taken[3]);
      const QRect * given = call(this, static_cast<int>(r), opt, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::subElementRect(r, opt);
  }

  //  QRect QQC2::QMacStyle::subControlRect(ComplexControl cc, const
  //      QStyleOptionComplex *opt, SubControl sc) const
  QRect subControlRect(
      QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      QStyle::SubControl sc) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall4 call = reinterpret_cast<CuteQQC2_QMacStyleCall4>(taken[4]);
      const QRect * given = call(this, static_cast<int>(cc), opt, static_cast<int>(sc), &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::subControlRect(cc, opt, sc);
  }

  //  SubControl QQC2::QMacStyle::hitTestComplexControl(ComplexControl cc,
  //      const QStyleOptionComplex *opt, const QPoint &pt) const
  QStyle::SubControl hitTestComplexControl(
      QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      const QPoint &pt) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall5 call = reinterpret_cast<CuteQQC2_QMacStyleCall5>(taken[5]);
      int given = call(this, static_cast<int>(cc), opt, &pt, &handled);
      if (handled) return static_cast<QStyle::SubControl>(given);
    }
    return QQC2::QMacStyle::hitTestComplexControl(cc, opt, pt);
  }

  //  QSize QQC2::QMacStyle::sizeFromContents(ContentsType ct, const
  //      QStyleOption *opt, const QSize &contentsSize) const
  QSize sizeFromContents(
      QStyle::ContentsType ct,
      const QQC2::QStyleOption *opt,
      const QSize &contentsSize) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall6 call = reinterpret_cast<CuteQQC2_QMacStyleCall6>(taken[6]);
      const QSize * given = call(this, static_cast<int>(ct), opt, &contentsSize, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::sizeFromContents(ct, opt, contentsSize);
  }

  //  QFont QQC2::QMacStyle::font(ControlElement element, const
  //      QStyle::State state) const
  QFont font(
      QStyle::ControlElement element,
      const QQC2::QStyle::State state) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall7 call = reinterpret_cast<CuteQQC2_QMacStyleCall7>(taken[7]);
      const QFont * given = call(this, static_cast<int>(element), static_cast<int>(state.toInt()), &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::font(element, state);
  }

  //  QMargins QQC2::QMacStyle::ninePatchMargins(ComplexControl cc, const
  //      QStyleOptionComplex *opt, const QSize &imageSize) const
  QMargins ninePatchMargins(
      QStyle::ComplexControl cc,
      const QQC2::QStyleOptionComplex *opt,
      const QSize &imageSize) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall8 call = reinterpret_cast<CuteQQC2_QMacStyleCall8>(taken[8]);
      const QMargins * given = call(this, static_cast<int>(cc), opt, &imageSize, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::ninePatchMargins(cc, opt, imageSize);
  }

  //  int QQC2::QMacStyle::pixelMetric(PixelMetric pm, const QStyleOption
  //      *opt) const
  int pixelMetric(
      QStyle::PixelMetric pm,
      const QQC2::QStyleOption *opt) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall9 call = reinterpret_cast<CuteQQC2_QMacStyleCall9>(taken[9]);
      int given = call(this, static_cast<int>(pm), opt, &handled);
      if (handled) return given;
    }
    return QQC2::QMacStyle::pixelMetric(pm, opt);
  }

  //  int QQC2::QMacStyle::styleHint(StyleHint sh, const QStyleOption *opt,
  //      QStyleHintReturn *shret) const
  int styleHint(
      QStyle::StyleHint sh,
      const QQC2::QStyleOption *opt,
      QQC2::QStyleHintReturn *shret) const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall10 call = reinterpret_cast<CuteQQC2_QMacStyleCall10>(taken[10]);
      int given = call(this, static_cast<int>(sh), opt, shret, &handled);
      if (handled) return given;
    }
    return QQC2::QMacStyle::styleHint(sh, opt, shret);
  }

  //  QPixmap QQC2::QMacStyle::standardPixmap(StandardPixmap sp, const
  //      QStyleOption *opt) const
  QPixmap standardPixmap(
      QStyle::StandardPixmap sp,
      const QQC2::QStyleOption *opt) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall11 call = reinterpret_cast<CuteQQC2_QMacStyleCall11>(taken[11]);
      const QPixmap * given = call(this, static_cast<int>(sp), opt, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::standardPixmap(sp, opt);
  }

  //  QIcon QQC2::QMacStyle::standardIcon(StandardPixmap standardIcon,
  //      const QStyleOption *opt) const
  QIcon standardIcon(
      QStyle::StandardPixmap standardIcon,
      const QQC2::QStyleOption *opt) const override {
    if (taken[14]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall14 call = reinterpret_cast<CuteQQC2_QMacStyleCall14>(taken[14]);
      const QIcon * given = call(this, static_cast<int>(standardIcon), opt, &handled);
      if (handled && given) return *given;
    }
    return QQC2::QMacStyle::standardIcon(standardIcon, opt);
  }

  //  void QQC2::QMacStyle::handleThemeChange()
  void handleThemeChange() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall15 call = reinterpret_cast<CuteQQC2_QMacStyleCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQC2::QMacStyle::handleThemeChange();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[36]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall36 call = reinterpret_cast<CuteQQC2_QMacStyleCall36>(taken[36]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[37]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall37 call = reinterpret_cast<CuteQQC2_QMacStyleCall37>(taken[37]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[38]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall38 call = reinterpret_cast<CuteQQC2_QMacStyleCall38>(taken[38]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[39]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall39 call = reinterpret_cast<CuteQQC2_QMacStyleCall39>(taken[39]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[40]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall40 call = reinterpret_cast<CuteQQC2_QMacStyleCall40>(taken[40]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[41]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall41 call = reinterpret_cast<CuteQQC2_QMacStyleCall41>(taken[41]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[42]) {
      int handled = 0;
      CuteQQC2_QMacStyleCall42 call = reinterpret_cast<CuteQQC2_QMacStyleCall42>(taken[42]);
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
    return cuteClassMeta ? cuteClassMeta : QQC2::QMacStyle::metaObject();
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
    return QQC2::QMacStyle::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QString QQC2::QMacStyle::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN4QQC29QMacStyle2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQC2::QMacStyle::tr(s, c, n));
}

//  a Python function taken by a CuteQQC2_QMacStyle, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQC2_QMacStyle(
    QQC2::QMacStyle *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQC2_QMacStyle *>(self)->take(key, call);
}

//  the method list moc wrote for QQC2::QMacStyle, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQC2_QMacStyle() {
  return &QQC2::QMacStyle::staticMetaObject;
}

//  void QQC2::QMacStyle::drawPrimitive(PrimitiveElement pe, const
//      QStyleOption *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC29QMacStyle13drawPrimitiveENS_6QStyle16PrimitiveElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::PrimitiveElement pe,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->QQC2::QMacStyle::drawPrimitive(pe, opt, p);
}

//  void QQC2::QMacStyle::drawControl(ControlElement element, const
//      QStyleOption *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC29QMacStyle11drawControlENS_6QStyle14ControlElementEPKNS_12QStyleOptionEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ControlElement element,
    const QQC2::QStyleOption *opt,
    QPainter *p) {
  self->QQC2::QMacStyle::drawControl(element, opt, p);
}

//  void QQC2::QMacStyle::drawComplexControl(ComplexControl cc, const
//      QStyleOptionComplex *opt, QPainter *p) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC29QMacStyle18drawComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexEP8QPainter(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QPainter *p) {
  self->QQC2::QMacStyle::drawComplexControl(cc, opt, p);
}

//  QRect QQC2::QMacStyle::subElementRect(SubElement r, const QStyleOption
//      *opt) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK4QQC29QMacStyle14subElementRectENS_6QStyle10SubElementEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::SubElement r,
    const QQC2::QStyleOption *opt) {
  return new QRect(self->QQC2::QMacStyle::subElementRect(r, opt));
}

//  QRect QQC2::QMacStyle::subControlRect(ComplexControl cc, const
//      QStyleOptionComplex *opt, SubControl sc) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK4QQC29QMacStyle14subControlRectENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexENS1_10SubControlE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    QQC2::QStyle::SubControl sc) {
  return new QRect(self->QQC2::QMacStyle::subControlRect(cc, opt, sc));
}

//  SubControl QQC2::QMacStyle::hitTestComplexControl(ComplexControl cc,
//      const QStyleOptionComplex *opt, const QPoint &pt) const
extern "C" Q_DECL_EXPORT
QQC2::QStyle::SubControl ritual_own_ZNK4QQC29QMacStyle21hitTestComplexControlENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK6QPoint(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QPoint *pt) {
  return self->QQC2::QMacStyle::hitTestComplexControl(cc, opt, *pt);
}

//  QSize QQC2::QMacStyle::sizeFromContents(ContentsType ct, const
//      QStyleOption *opt, const QSize &contentsSize) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK4QQC29QMacStyle16sizeFromContentsENS_6QStyle12ContentsTypeEPKNS_12QStyleOptionERK5QSize(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ContentsType ct,
    const QQC2::QStyleOption *opt,
    const QSize *contentsSize) {
  return new QSize(
      self->QQC2::QMacStyle::sizeFromContents(
          ct,
          opt,
          *contentsSize));
}

//  QFont QQC2::QMacStyle::font(ControlElement element, const QStyle::State
//      state) const
extern "C" Q_DECL_EXPORT
QFont *ritual_own_ZNK4QQC29QMacStyle4fontENS_6QStyle14ControlElementE6QFlagsINS1_9StateFlagEE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ControlElement element,
    int state) {
  return new QFont(
      self->QQC2::QMacStyle::font(
          element,
          QFlags<QQC2::QStyle::StateFlag>::fromInt(state)));
}

//  QMargins QQC2::QMacStyle::ninePatchMargins(ComplexControl cc, const
//      QStyleOptionComplex *opt, const QSize &imageSize) const
extern "C" Q_DECL_EXPORT
QMargins *ritual_own_ZNK4QQC29QMacStyle16ninePatchMarginsENS_6QStyle14ComplexControlEPKNS_19QStyleOptionComplexERK5QSize(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::ComplexControl cc,
    const QQC2::QStyleOptionComplex *opt,
    const QSize *imageSize) {
  return new QMargins(
      self->QQC2::QMacStyle::ninePatchMargins(
          cc,
          opt,
          *imageSize));
}

//  int QQC2::QMacStyle::pixelMetric(PixelMetric pm, const QStyleOption *opt)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK4QQC29QMacStyle11pixelMetricENS_6QStyle11PixelMetricEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::PixelMetric pm,
    const QQC2::QStyleOption *opt) {
  return self->QQC2::QMacStyle::pixelMetric(pm, opt);
}

//  int QQC2::QMacStyle::styleHint(StyleHint sh, const QStyleOption *opt,
//      QStyleHintReturn *shret) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK4QQC29QMacStyle9styleHintENS_6QStyle9StyleHintEPKNS_12QStyleOptionEPNS_16QStyleHintReturnE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StyleHint sh,
    const QQC2::QStyleOption *opt,
    QQC2::QStyleHintReturn *shret) {
  return self->QQC2::QMacStyle::styleHint(sh, opt, shret);
}

//  QPixmap QQC2::QMacStyle::standardPixmap(StandardPixmap sp, const
//      QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZNK4QQC29QMacStyle14standardPixmapENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StandardPixmap sp,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(self->QQC2::QMacStyle::standardPixmap(sp, opt));
}

//  QPixmap QQC2::QMacStyle::generatedIconPixmap(QIcon::Mode iconMode, const
//      QPixmap &pixmap, const QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZNK4QQC29QMacStyle19generatedIconPixmapEN5QIcon4ModeERK7QPixmapPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QIcon::Mode iconMode,
    const QPixmap *pixmap,
    const QQC2::QStyleOption *opt) {
  return new QPixmap(
      self->QQC2::QMacStyle::generatedIconPixmap(
          iconMode,
          *pixmap,
          opt));
}

//  void QQC2::QMacStyle::drawItemText(QPainter *p, const QRect &r, int
//      flags, const QPalette &pal, bool enabled, const QString &text,
//      QPalette::ColorRole textRole) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC29QMacStyle12drawItemTextEP8QPainterRK5QRectiRK8QPalettebRK7QStringNS6_9ColorRoleE(
    const QQC2::QMacStyle *self,
    QPainter *p,
    const QRect *r,
    int flags,
    const QPalette *pal,
    bool enabled,
    const QString *text,
    QPalette::ColorRole textRole) {
  self->QQC2::QMacStyle::drawItemText(
      p,
      *r,
      flags,
      *pal,
      enabled,
      *text,
      textRole);
}

//  QIcon QQC2::QMacStyle::standardIcon(StandardPixmap standardIcon, const
//      QStyleOption *opt) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_own_ZNK4QQC29QMacStyle12standardIconENS_6QStyle14StandardPixmapEPKNS_12QStyleOptionE(
    const QQC2::QMacStyle *self,
    QQC2::QStyle::StandardPixmap standardIcon,
    const QQC2::QStyleOption *opt) {
  return new QIcon(self->QQC2::QMacStyle::standardIcon(standardIcon, opt));
}

//  void QQC2::QMacStyle::handleThemeChange()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN4QQC29QMacStyle17handleThemeChangeEv(
    QQC2::QMacStyle *self) {
  self->QQC2::QMacStyle::handleThemeChange();
}

#endif  // defined(Q_OS_MACOS)
