//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltype_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltype_p_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypePrivate::Enums, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypePrivate_Enums() {
  return new QMetaType(QMetaType::fromType<QQmlTypePrivate::Enums>());
}
