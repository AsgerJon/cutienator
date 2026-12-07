//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmlmetadependencies_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlMeta/QtQmlMeta>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlMeta/private/qqmlmetadependencies_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QQmlMetaDependencies::collect()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQmlMetaDependencies7collectEv() {
  return QQmlMetaDependencies::collect();
}

//  QQmlMetaDependencies::~QQmlMetaDependencies()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlMetaDependenciesD1Ev(QQmlMetaDependencies *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlMetaDependencies::QQmlMetaDependencies()
extern "C" Q_DECL_EXPORT
QQmlMetaDependencies *ritual_ZN20QQmlMetaDependenciesC1Ev() {
  return new QQmlMetaDependencies();
}

//  QQmlMetaDependencies::QQmlMetaDependencies(const QQmlMetaDependencies
//      &other)
extern "C" Q_DECL_EXPORT
QQmlMetaDependencies *ritual_ZN20QQmlMetaDependenciesC1ERKS_(
    const QQmlMetaDependencies *other) {
  return new QQmlMetaDependencies(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlMetaDependencies, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMetaDependencies() {
  return new QMetaType(QMetaType::fromType<QQmlMetaDependencies>());
}
