//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscontextualtypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljscontextualtypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::FileSelectorInfo::~FileSelectorInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS16FileSelectorInfoD1Ev(QQmlJS::FileSelectorInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJS::FileSelectorInfo::FileSelectorInfo()
extern "C" Q_DECL_EXPORT
QQmlJS::FileSelectorInfo *ritual_ZN6QQmlJS16FileSelectorInfoC1Ev() {
  return new QQmlJS::FileSelectorInfo();
}

//  QQmlJS::FileSelectorInfo::FileSelectorInfo(const QQmlJS::FileSelectorInfo
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJS::FileSelectorInfo *ritual_ZN6QQmlJS16FileSelectorInfoC1ERKS0_(
    const QQmlJS::FileSelectorInfo *other) {
  return new QQmlJS::FileSelectorInfo(*other);
}

//  reads the data member QList<FileSelectedType>
//      QQmlJS::FileSelectorInfo::fileSelectedTypes
extern "C" Q_DECL_EXPORT
QList<QQmlJS::FileSelectedType> *ritual_get_6QQmlJS16FileSelectorInfo17fileSelectedTypes(
    QQmlJS::FileSelectorInfo *self) {
  return &self->fileSelectedTypes;
}

//  writes the data member QList<FileSelectedType>
//      QQmlJS::FileSelectorInfo::fileSelectedTypes
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS16FileSelectorInfo17fileSelectedTypes(
    QQmlJS::FileSelectorInfo *self,
    const QList<QQmlJS::FileSelectedType> *value) {
  self->fileSelectedTypes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::FileSelectorInfo, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_FileSelectorInfo() {
  return new QMetaType(QMetaType::fromType<QQmlJS::FileSelectorInfo>());
}
