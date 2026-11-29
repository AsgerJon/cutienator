//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4qmlcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4qmlcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Heap::QmlContextOffsetStruct::~QmlContextOffsetStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Heap22QmlContextOffsetStructD1Ev(
    QV4::Heap::QmlContextOffsetStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Heap::QmlContextOffsetStruct::QmlContextOffsetStruct()
extern "C" Q_DECL_EXPORT
QV4::Heap::QmlContextOffsetStruct *ritual_ZN3QV44Heap22QmlContextOffsetStructC1Ev() {
  return new QV4::Heap::QmlContextOffsetStruct();
}

//  QV4::Heap::QmlContextOffsetStruct::QmlContextOffsetStruct(const
//      QV4::Heap::QmlContextOffsetStruct &other)
extern "C" Q_DECL_EXPORT
QV4::Heap::QmlContextOffsetStruct *ritual_ZN3QV44Heap22QmlContextOffsetStructC1ERKS1_(
    const QV4::Heap::QmlContextOffsetStruct *other) {
  return new QV4::Heap::QmlContextOffsetStruct(*other);
}
