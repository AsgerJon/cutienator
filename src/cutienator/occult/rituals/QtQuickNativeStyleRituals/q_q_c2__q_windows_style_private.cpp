//  Edited by hand on 2026-11-25 from the file the generator wrote from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h,
//  Qt 6.12.0, as the Qt of Windows installs it. The generator's
//  include of 'qtquicknativestyleexports.h' stood outside the '#if',
//  and Qt's Linux kit lacks it: it is gone, as are the includes of
//  QtWidgets, which the class does not use. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickwindowsstyle_p_p.h>
#include <QtGui/qwindow.h>

//  QWindowsStyle *QQC2::QWindowsStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQC2::QWindowsStyle *ritual_ZN4QQC220QWindowsStylePrivate6q_funcEv(
    QQC2::QWindowsStylePrivate *self) {
  return self->q_func();
}

//  const QWindowsStyle *QQC2::QWindowsStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QWindowsStyle *ritual_ZNK4QQC220QWindowsStylePrivate6q_funcEv(
    const QQC2::QWindowsStylePrivate *self) {
  return self->q_func();
}

//  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QStyleOption
//      *option)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPKNS_12QStyleOptionE(
    const QQC2::QStyleOption *option) {
  return QQC2::QWindowsStylePrivate::devicePixelRatio(option);
}

//  qreal QQC2::QWindowsStylePrivate::devicePixelRatio(const QWindow *win)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN4QQC220QWindowsStylePrivate16devicePixelRatioEPK7QWindow(
    const QWindow *win) {
  return QQC2::QWindowsStylePrivate::devicePixelRatio(win);
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_WIN)
#include <QtGui/qcolor.h>

//  reads the data member int QQC2::QWindowsStylePrivate::menuBarTimer
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC220QWindowsStylePrivate12menuBarTimer(
    QQC2::QWindowsStylePrivate *self) {
  return self->menuBarTimer;
}

//  writes the data member int QQC2::QWindowsStylePrivate::menuBarTimer
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate12menuBarTimer(
    QQC2::QWindowsStylePrivate *self,
    int value) {
  self->menuBarTimer = value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate19inactiveCaptionText(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveCaptionText;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionText
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate19inactiveCaptionText(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionText = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate18activeCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->activeCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::activeCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate18activeCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate26activeGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->activeGradientCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::activeGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate26activeGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->activeGradientCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate20inactiveCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate20inactiveCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveCaptionColor = *value;
}

//  reads the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QQC220QWindowsStylePrivate28inactiveGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self) {
  return &self->inactiveGradientCaptionColor;
}

//  writes the data member QColor
//      QQC2::QWindowsStylePrivate::inactiveGradientCaptionColor
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC220QWindowsStylePrivate28inactiveGradientCaptionColor(
    QQC2::QWindowsStylePrivate *self,
    const QColor *value) {
  self->inactiveGradientCaptionColor = *value;
}

#endif  // defined(Q_OS_WIN)
