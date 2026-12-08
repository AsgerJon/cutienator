//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwindowsstyle_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(style_windows)
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwindowsstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwindowsstyle_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QWindowsStylePrivate that Python can take functions over in. Every QWindowsStylePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(tabbar)
typedef void (*CuteQWindowsStylePrivateCall0)(const void *, const QStyleOptionTab *, const QWidget *, QRect *, QRect *, int *);
#endif  // QT_CONFIG(tabbar)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWindowsStylePrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWindowsStylePrivate : public QWindowsStylePrivate {
public:
  using QWindowsStylePrivate::QWindowsStylePrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(tabbar)
    if (!std::strcmp(key, "_ZNK19QCommonStylePrivate9tabLayoutEPK15QStyleOptionTabPK7QWidgetP5QRectS7_")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(tabbar)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(tabbar)
  //  void QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt, const
  //      QWidget *widget, QRect *textRect, QRect *pixmapRect) const
  void tabLayout(
      const QStyleOptionTab *opt,
      const QWidget *widget,
      QRect *textRect,
      QRect *pixmapRect) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowsStylePrivateCall0 call = reinterpret_cast<CuteQWindowsStylePrivateCall0>(taken[0]);
      call(this, opt, widget, textRect, pixmapRect, &handled);
      if (handled) return;
    }
    QCommonStylePrivate::tabLayout(opt, widget, textRect, pixmapRect);
  }
#endif  // QT_CONFIG(tabbar)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowsStylePrivateCall1 call = reinterpret_cast<CuteQWindowsStylePrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWindowsStyle *QWindowsStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QWindowsStyle *ritual_ZN20QWindowsStylePrivate6q_funcEv(
    QWindowsStylePrivate *self) {
  return self->q_func();
}

//  const QWindowsStyle *QWindowsStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWindowsStyle *ritual_ZNK20QWindowsStylePrivate6q_funcEv(
    const QWindowsStylePrivate *self) {
  return self->q_func();
}

//  QWindowsStylePrivate::QWindowsStylePrivate()
extern "C" Q_DECL_EXPORT
QWindowsStylePrivate *ritual_ZN20QWindowsStylePrivateC1Ev() {
  return new CuteQWindowsStylePrivate();
}

//  int QWindowsStylePrivate::pixelMetricFromSystemDp(QStyle::PixelMetric pm,
//      const QStyleOption *option, const QWidget *widget)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QWindowsStylePrivate23pixelMetricFromSystemDpEN6QStyle11PixelMetricEPK12QStyleOptionPK7QWidget(
    QStyle::PixelMetric pm,
    const QStyleOption *option,
    const QWidget *widget) {
  return QWindowsStylePrivate::pixelMetricFromSystemDp(pm, option, widget);
}

//  int QWindowsStylePrivate::fixedPixelMetric(QStyle::PixelMetric pm)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QWindowsStylePrivate16fixedPixelMetricEN6QStyle11PixelMetricE(
    QStyle::PixelMetric pm) {
  return QWindowsStylePrivate::fixedPixelMetric(pm);
}

//  qreal QWindowsStylePrivate::nativeMetricScaleFactor(const QWidget
//      *widget)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QWindowsStylePrivate23nativeMetricScaleFactorEPK7QWidget(
    const QWidget *widget) {
  return QWindowsStylePrivate::nativeMetricScaleFactor(widget);
}

//  bool QWindowsStylePrivate::hasSeenAlt(const QWidget *widget) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QWindowsStylePrivate10hasSeenAltEPK7QWidget(
    const QWindowsStylePrivate *self,
    const QWidget *widget) {
  return self->hasSeenAlt(widget);
}

//  bool QWindowsStylePrivate::altDown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QWindowsStylePrivate7altDownEv(
    const QWindowsStylePrivate *self) {
  return self->altDown();
}

//  a Python function taken by a CuteQWindowsStylePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowsStylePrivate(
    QWindowsStylePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowsStylePrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(style_windows)
#endif  // QT_CONFIG(style_windows)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)
#include <QtGui/qcolor.h>

//  reads the data member bool QWindowsStylePrivate::alt_down
extern "C" Q_DECL_EXPORT
bool ritual_get_20QWindowsStylePrivate8alt_down(QWindowsStylePrivate *self) {
  return self->alt_down;
}

//  writes the data member bool QWindowsStylePrivate::alt_down
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate8alt_down(
    QWindowsStylePrivate *self,
    bool value) {
  self->alt_down = value;
}

//  reads the data member QColor QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QWindowsStylePrivate19inactiveCaptionText(
    QWindowsStylePrivate *self) {
  return &self->inactiveCaptionText;
}

//  writes the data member QColor QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate19inactiveCaptionText(
    QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionText = *value;
}

//  reads the data member QColor QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QWindowsStylePrivate18activeCaptionColor(
    QWindowsStylePrivate *self) {
  return &self->activeCaptionColor;
}

//  writes the data member QColor QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate18activeCaptionColor(
    QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeCaptionColor = *value;
}

//  reads the data member QColor
//      QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QWindowsStylePrivate26activeGradientCaptionColor(
    QWindowsStylePrivate *self) {
  return &self->activeGradientCaptionColor;
}

//  writes the data member QColor
//      QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate26activeGradientCaptionColor(
    QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeGradientCaptionColor = *value;
}

//  reads the data member QColor QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QWindowsStylePrivate20inactiveCaptionColor(
    QWindowsStylePrivate *self) {
  return &self->inactiveCaptionColor;
}

//  writes the data member QColor QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate20inactiveCaptionColor(
    QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionColor = *value;
}

//  reads the data member QColor
//      QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QWindowsStylePrivate28inactiveGradientCaptionColor(
    QWindowsStylePrivate *self) {
  return &self->inactiveGradientCaptionColor;
}

//  writes the data member QColor
//      QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QWindowsStylePrivate28inactiveGradientCaptionColor(
    QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveGradientCaptionColor = *value;
}

#endif  // QT_CONFIG(style_windows)
#endif  // QT_CONFIG(style_windows)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(style_windows)
#if QT_CONFIG(style_windows)

//  the QMetaType of QWindowsStylePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowsStylePrivate() {
  return new QMetaType(QMetaType::fromType<QWindowsStylePrivate>());
}

#endif  // QT_CONFIG(style_windows)
#endif  // QT_CONFIG(style_windows)
