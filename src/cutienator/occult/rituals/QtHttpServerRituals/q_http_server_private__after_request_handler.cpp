//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserver_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHttpServerPrivate::AfterRequestHandler::AfterRequestHandler()
extern "C" Q_DECL_EXPORT
QHttpServerPrivate::AfterRequestHandler *ritual_ZN18QHttpServerPrivate19AfterRequestHandlerC1Ev() {
  return new QHttpServerPrivate::AfterRequestHandler();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerPrivate::AfterRequestHandler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerPrivate_AfterRequestHandler() {
  return new QMetaType(QMetaType::fromType<QHttpServerPrivate::AfterRequestHandler>());
}
