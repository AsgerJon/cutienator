//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_HIGHDPISCALING)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qhighdpiscaling_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QHighDpiScaling::ScreenFactor::ScreenFactor(QString name, qreal factor)
extern "C" Q_DECL_EXPORT
QHighDpiScaling::ScreenFactor *ritual_ZN15QHighDpiScaling12ScreenFactorC1E7QStringd(
    const QString *name,
    qreal factor) {
  return new QHighDpiScaling::ScreenFactor(*name, factor);
}

//  reads the data member QString QHighDpiScaling::ScreenFactor::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QHighDpiScaling12ScreenFactor4name(
    QHighDpiScaling::ScreenFactor *self) {
  return new QString(self->name);
}

//  writes the data member QString QHighDpiScaling::ScreenFactor::name
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling12ScreenFactor4name(
    QHighDpiScaling::ScreenFactor *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member qreal QHighDpiScaling::ScreenFactor::factor
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QHighDpiScaling12ScreenFactor6factor(
    QHighDpiScaling::ScreenFactor *self) {
  return self->factor;
}

//  writes the data member qreal QHighDpiScaling::ScreenFactor::factor
extern "C" Q_DECL_EXPORT
void ritual_set_15QHighDpiScaling12ScreenFactor6factor(
    QHighDpiScaling::ScreenFactor *self,
    qreal value) {
  self->factor = value;
}

#endif  // !defined(QT_NO_HIGHDPISCALING)
