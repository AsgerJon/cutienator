//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdirentryinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdirentryinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qfileinfo.h>

//  const QFileInfo &QDirEntryInfo::Iterator::ensureFileInfo()
extern "C" Q_DECL_EXPORT
QFileInfo *ritual_ZN13QDirEntryInfo8Iterator14ensureFileInfoEv(
    QDirEntryInfo::Iterator *self) {
  return new QFileInfo(self->ensureFileInfo());
}

//  QDirEntryInfo::Iterator::Iterator()
extern "C" Q_DECL_EXPORT
QDirEntryInfo::Iterator *ritual_ZN13QDirEntryInfo8IteratorC1Ev() {
  return new QDirEntryInfo::Iterator();
}

//  reads the data member const QAbstractFileEngineIterator *
//      QDirEntryInfo::Iterator::iterator
extern "C" Q_DECL_EXPORT
const QAbstractFileEngineIterator *ritual_get_13QDirEntryInfo8Iterator8iterator(
    QDirEntryInfo::Iterator *self) {
  return self->iterator;
}

//  writes the data member const QAbstractFileEngineIterator *
//      QDirEntryInfo::Iterator::iterator
extern "C" Q_DECL_EXPORT
void ritual_set_13QDirEntryInfo8Iterator8iterator(
    QDirEntryInfo::Iterator *self,
    const QAbstractFileEngineIterator *value) {
  self->iterator = value;
}

//  reads the data member std::optional<QFileInfo>
//      QDirEntryInfo::Iterator::fileInfo
extern "C" Q_DECL_EXPORT
QFileInfo *ritual_get_13QDirEntryInfo8Iterator8fileInfo(
    QDirEntryInfo::Iterator *self) {
  return [](std::optional<QFileInfo> given) -> QFileInfo * {
    return given ? new QFileInfo(std::move(*given)) : nullptr;
  }(self->fileInfo);
}

//  writes the data member std::optional<QFileInfo>
//      QDirEntryInfo::Iterator::fileInfo
extern "C" Q_DECL_EXPORT
void ritual_set_13QDirEntryInfo8Iterator8fileInfo(
    QDirEntryInfo::Iterator *self,
    const QFileInfo *value) {
  self->fileInfo = value ? std::optional<QFileInfo>(*value) : std::optional<QFileInfo>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDirEntryInfo::Iterator::~Iterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDirEntryInfo8IteratorD1Ev(QDirEntryInfo::Iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDirEntryInfo::Iterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDirEntryInfo_Iterator() {
  return new QMetaType(QMetaType::fromType<QDirEntryInfo::Iterator>());
}
