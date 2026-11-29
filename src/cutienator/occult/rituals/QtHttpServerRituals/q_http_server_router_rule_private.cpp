//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrouterrule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrouterrule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qregularexpression.h>

//  QHttpServerRouterRulePrivate::QHttpServerRouterRulePrivate()
extern "C" Q_DECL_EXPORT
QHttpServerRouterRulePrivate *ritual_ZN28QHttpServerRouterRulePrivateC1Ev() {
  return new QHttpServerRouterRulePrivate();
}

//  reads the data member QString QHttpServerRouterRulePrivate::pathPattern
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QHttpServerRouterRulePrivate11pathPattern(
    QHttpServerRouterRulePrivate *self) {
  return new QString(self->pathPattern);
}

//  writes the data member QString QHttpServerRouterRulePrivate::pathPattern
extern "C" Q_DECL_EXPORT
void ritual_set_28QHttpServerRouterRulePrivate11pathPattern(
    QHttpServerRouterRulePrivate *self,
    const QString *value) {
  self->pathPattern = *value;
}

//  reads the data member QHttpServerRequest::Methods
//      QHttpServerRouterRulePrivate::methods
extern "C" Q_DECL_EXPORT
int ritual_get_28QHttpServerRouterRulePrivate7methods(
    QHttpServerRouterRulePrivate *self) {
  return static_cast<int>(self->methods.toInt());
}

//  writes the data member QHttpServerRequest::Methods
//      QHttpServerRouterRulePrivate::methods
extern "C" Q_DECL_EXPORT
void ritual_set_28QHttpServerRouterRulePrivate7methods(
    QHttpServerRouterRulePrivate *self,
    int value) {
  self->methods = QFlags<QHttpServerRequest::Method>::fromInt(value);
}

//  reads the data member QRegularExpression
//      QHttpServerRouterRulePrivate::pathRegexp
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_28QHttpServerRouterRulePrivate10pathRegexp(
    QHttpServerRouterRulePrivate *self) {
  return &self->pathRegexp;
}

//  writes the data member QRegularExpression
//      QHttpServerRouterRulePrivate::pathRegexp
extern "C" Q_DECL_EXPORT
void ritual_set_28QHttpServerRouterRulePrivate10pathRegexp(
    QHttpServerRouterRulePrivate *self,
    const QRegularExpression *value) {
  self->pathRegexp = *value;
}
