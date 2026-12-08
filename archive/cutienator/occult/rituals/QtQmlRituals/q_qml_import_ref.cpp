//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypenamecache_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypenamecache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlImportRef::QQmlImportRef()
extern "C" Q_DECL_EXPORT
QQmlImportRef *ritual_ZN13QQmlImportRefC1Ev() {
  return new QQmlImportRef();
}

//  QQmlImportRef::~QQmlImportRef()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlImportRefD1Ev(QQmlImportRef *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmltypemoduleversion_p.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlImportRef::QQmlImportRef(const QQmlImportRef &other)
extern "C" Q_DECL_EXPORT
QQmlImportRef *ritual_ZN13QQmlImportRefC1ERKS_(const QQmlImportRef *other) {
  return new QQmlImportRef(*other);
}

//  reads the data member QList<QQmlTypeModuleVersion> QQmlImportRef::modules
extern "C" Q_DECL_EXPORT
QList<QQmlTypeModuleVersion> *ritual_get_13QQmlImportRef7modules(
    QQmlImportRef *self) {
  return &self->modules;
}

//  writes the data member QList<QQmlTypeModuleVersion>
//      QQmlImportRef::modules
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlImportRef7modules(
    QQmlImportRef *self,
    const QList<QQmlTypeModuleVersion> *value) {
  self->modules = *value;
}

//  reads the data member int QQmlImportRef::scriptIndex
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlImportRef11scriptIndex(QQmlImportRef *self) {
  return self->scriptIndex;
}

//  writes the data member int QQmlImportRef::scriptIndex
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlImportRef11scriptIndex(
    QQmlImportRef *self,
    int value) {
  self->scriptIndex = value;
}

//  reads the data member QString QQmlImportRef::m_qualifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlImportRef11m_qualifier(QQmlImportRef *self) {
  return new QString(self->m_qualifier);
}

//  writes the data member QString QQmlImportRef::m_qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlImportRef11m_qualifier(
    QQmlImportRef *self,
    const QString *value) {
  self->m_qualifier = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlImportRef, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlImportRef() {
  return new QMetaType(QMetaType::fromType<QQmlImportRef>());
}
