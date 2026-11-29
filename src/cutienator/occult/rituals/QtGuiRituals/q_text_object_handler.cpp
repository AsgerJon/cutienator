//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qabstracttextdocumentlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTextObjectHandler::QTextObjectHandler()
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_ZN18QTextObjectHandlerC1Ev() {
  return new QTextObjectHandler();
}

//  QTextObjectHandler::~QTextObjectHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextObjectHandlerD1Ev(QTextObjectHandler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextObjectHandler::QTextObjectHandler(const QTextObjectHandler &other)
extern "C" Q_DECL_EXPORT
QTextObjectHandler *ritual_ZN18QTextObjectHandlerC1ERKS_(
    const QTextObjectHandler *other) {
  return new QTextObjectHandler(*other);
}

//  reads the data member QTextObjectInterface * QTextObjectHandler::iface
extern "C" Q_DECL_EXPORT
QTextObjectInterface *ritual_get_18QTextObjectHandler5iface(
    QTextObjectHandler *self) {
  return self->iface;
}

//  writes the data member QTextObjectInterface * QTextObjectHandler::iface
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectHandler5iface(
    QTextObjectHandler *self,
    QTextObjectInterface *value) {
  self->iface = value;
}
