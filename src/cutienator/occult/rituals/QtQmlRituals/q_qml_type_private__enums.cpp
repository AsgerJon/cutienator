//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmltype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTypePrivate::Enums::~Enums()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlTypePrivate5EnumsD1Ev(QQmlTypePrivate::Enums *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlTypePrivate::Enums::Enums()
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::Enums *ritual_ZN15QQmlTypePrivate5EnumsC1Ev() {
  return new QQmlTypePrivate::Enums();
}

//  QQmlTypePrivate::Enums::Enums(const QQmlTypePrivate::Enums &other)
extern "C" Q_DECL_EXPORT
QQmlTypePrivate::Enums *ritual_ZN15QQmlTypePrivate5EnumsC1ERKS0_(
    const QQmlTypePrivate::Enums *other) {
  return new QQmlTypePrivate::Enums(*other);
}
