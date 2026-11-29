//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlregexpfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlregexpfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRegExpFilter *ritual_ZN23QQmlRegExpFilterPrivate6q_funcEv(
    QQmlRegExpFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRegExpFilter *ritual_ZNK23QQmlRegExpFilterPrivate6q_funcEv(
    const QQmlRegExpFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qregularexpression.h>

//  QQmlRegExpFilterPrivate::QQmlRegExpFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRegExpFilterPrivate *ritual_ZN23QQmlRegExpFilterPrivateC1Ev() {
  return new QQmlRegExpFilterPrivate();
}

//  reads the data member QRegularExpression QQmlRegExpFilterPrivate::regExp
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23QQmlRegExpFilterPrivate6regExp(
    QQmlRegExpFilterPrivate *self) {
  return &self->regExp;
}

//  writes the data member QRegularExpression QQmlRegExpFilterPrivate::regExp
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlRegExpFilterPrivate6regExp(
    QQmlRegExpFilterPrivate *self,
    const QRegularExpression *value) {
  self->regExp = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
