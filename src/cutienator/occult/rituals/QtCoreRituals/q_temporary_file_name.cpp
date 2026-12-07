//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qtemporaryfile_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-30: the getter of 'path', a QString on Windows, gives it
//  in UTF-8 there, as the setter reads one. Kept as it is when the generator
//  runs again.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qtemporaryfile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTemporaryFileName::~QTemporaryFileName()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTemporaryFileNameD1Ev(QTemporaryFileName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QTemporaryFileName::QTemporaryFileName(const QTemporaryFileName &other)
extern "C" Q_DECL_EXPORT
QTemporaryFileName *ritual_ZN18QTemporaryFileNameC1ERKS_(
    const QTemporaryFileName *other) {
  return new QTemporaryFileName(*other);
}

//  reads the data member QFileSystemEntry::NativePath
//      QTemporaryFileName::path
//  A QString on Windows, given in UTF-8, as the setter reads one.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QTemporaryFileName4path(QTemporaryFileName *self) {
  return new QByteArray([](const auto &member) -> QByteArray {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QByteArray>) {
      return member;
    } else if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QString>) {
      return member.toUtf8();
    } else {
      return member.toQByteArray();
    }
  }(self->path));
}

//  writes the data member QFileSystemEntry::NativePath
//      QTemporaryFileName::path
extern "C" Q_DECL_EXPORT
void ritual_set_18QTemporaryFileName4path(
    QTemporaryFileName *self,
    const QByteArray *value) {
  self->path = decltype(self->path)(*value);
}

//  reads the data member qsizetype QTemporaryFileName::pos
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QTemporaryFileName3pos(QTemporaryFileName *self) {
  return self->pos;
}

//  writes the data member qsizetype QTemporaryFileName::pos
extern "C" Q_DECL_EXPORT
void ritual_set_18QTemporaryFileName3pos(
    QTemporaryFileName *self,
    qsizetype value) {
  self->pos = value;
}

//  reads the data member qsizetype QTemporaryFileName::length
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QTemporaryFileName6length(QTemporaryFileName *self) {
  return self->length;
}

//  writes the data member qsizetype QTemporaryFileName::length
extern "C" Q_DECL_EXPORT
void ritual_set_18QTemporaryFileName6length(
    QTemporaryFileName *self,
    qsizetype value) {
  self->length = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTemporaryFileName, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTemporaryFileName() {
  return new QMetaType(QMetaType::fromType<QTemporaryFileName>());
}
