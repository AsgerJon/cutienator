//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4jsonobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4jsonobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::ObjectItem::ObjectItem(const QV4::Object *o)
extern "C" Q_DECL_EXPORT
QV4::ObjectItem *ritual_ZN3QV410ObjectItemC1EPKNS_6ObjectE(
    const QV4::Object *o) {
  return new QV4::ObjectItem(o);
}

//  QV4::ObjectItem::~ObjectItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410ObjectItemD1Ev(QV4::ObjectItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ObjectItem::ObjectItem(const QV4::ObjectItem &other)
extern "C" Q_DECL_EXPORT
QV4::ObjectItem *ritual_ZN3QV410ObjectItemC1ERKS0_(
    const QV4::ObjectItem *other) {
  return new QV4::ObjectItem(*other);
}

//  reads the data member const QV4::Object * QV4::ObjectItem::o
extern "C" Q_DECL_EXPORT
const QV4::Object *ritual_get_3QV410ObjectItem1o(QV4::ObjectItem *self) {
  return self->o;
}

//  writes the data member const QV4::Object * QV4::ObjectItem::o
extern "C" Q_DECL_EXPORT
void ritual_set_3QV410ObjectItem1o(
    QV4::ObjectItem *self,
    const QV4::Object *value) {
  self->o = value;
}
