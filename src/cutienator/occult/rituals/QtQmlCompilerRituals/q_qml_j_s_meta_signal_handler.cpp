//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSMetaSignalHandler::~QQmlJSMetaSignalHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlJSMetaSignalHandlerD1Ev(QQmlJSMetaSignalHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler()
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_ZN23QQmlJSMetaSignalHandlerC1Ev() {
  return new QQmlJSMetaSignalHandler();
}

//  QQmlJSMetaSignalHandler::QQmlJSMetaSignalHandler(const
//      QQmlJSMetaSignalHandler &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaSignalHandler *ritual_ZN23QQmlJSMetaSignalHandlerC1ERKS_(
    const QQmlJSMetaSignalHandler *other) {
  return new QQmlJSMetaSignalHandler(*other);
}

//  reads the data member QStringList
//      QQmlJSMetaSignalHandler::signalParameters
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QQmlJSMetaSignalHandler16signalParameters(
    QQmlJSMetaSignalHandler *self) {
  return &self->signalParameters;
}

//  writes the data member QStringList
//      QQmlJSMetaSignalHandler::signalParameters
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlJSMetaSignalHandler16signalParameters(
    QQmlJSMetaSignalHandler *self,
    const QList<QString> *value) {
  self->signalParameters = *value;
}

//  reads the data member bool QQmlJSMetaSignalHandler::isMultiline
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlJSMetaSignalHandler11isMultiline(
    QQmlJSMetaSignalHandler *self) {
  return self->isMultiline;
}

//  writes the data member bool QQmlJSMetaSignalHandler::isMultiline
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlJSMetaSignalHandler11isMultiline(
    QQmlJSMetaSignalHandler *self,
    bool value) {
  self->isMultiline = value;
}
