//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qiconloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QIconDirInfo::QIconDirInfo(const QString &_path)
extern "C" Q_DECL_EXPORT
QIconDirInfo *ritual_ZN12QIconDirInfoC1ERK7QString(const QString *_path) {
  return new QIconDirInfo(*_path);
}

//  QIconDirInfo::~QIconDirInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QIconDirInfoD1Ev(QIconDirInfo *self) {
  delete self;
}

//  QList<QIconDirInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QIconDirInfo> *ritual_list_make_QIconDirInfo() {
  return new QList<QIconDirInfo>();
}

//  void QList<QIconDirInfo>::append(const QIconDirInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QIconDirInfo(
    QList<QIconDirInfo> *self,
    const QIconDirInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QIconDirInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QIconDirInfo(const QList<QIconDirInfo> *self) {
  return self->size();
}

//  const QIconDirInfo &QList<QIconDirInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QIconDirInfo *ritual_list_at_QIconDirInfo(
    const QList<QIconDirInfo> *self,
    long long index) {
  return new QIconDirInfo(self->at(index));
}

//  QList<QIconDirInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QIconDirInfo(QList<QIconDirInfo> *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)

//  QIconDirInfo::QIconDirInfo(const QIconDirInfo &other)
extern "C" Q_DECL_EXPORT
QIconDirInfo *ritual_ZN12QIconDirInfoC1ERKS_(const QIconDirInfo *other) {
  return new QIconDirInfo(*other);
}

//  reads the data member QString QIconDirInfo::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_12QIconDirInfo4path(QIconDirInfo *self) {
  return new QString(self->path);
}

//  writes the data member QString QIconDirInfo::path
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo4path(
    QIconDirInfo *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member short QIconDirInfo::size
extern "C" Q_DECL_EXPORT
short ritual_get_12QIconDirInfo4size(QIconDirInfo *self) {
  return self->size;
}

//  writes the data member short QIconDirInfo::size
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo4size(QIconDirInfo *self, short value) {
  self->size = value;
}

//  reads the data member short QIconDirInfo::maxSize
extern "C" Q_DECL_EXPORT
short ritual_get_12QIconDirInfo7maxSize(QIconDirInfo *self) {
  return self->maxSize;
}

//  writes the data member short QIconDirInfo::maxSize
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo7maxSize(QIconDirInfo *self, short value) {
  self->maxSize = value;
}

//  reads the data member short QIconDirInfo::minSize
extern "C" Q_DECL_EXPORT
short ritual_get_12QIconDirInfo7minSize(QIconDirInfo *self) {
  return self->minSize;
}

//  writes the data member short QIconDirInfo::minSize
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo7minSize(QIconDirInfo *self, short value) {
  self->minSize = value;
}

//  reads the data member short QIconDirInfo::threshold
extern "C" Q_DECL_EXPORT
short ritual_get_12QIconDirInfo9threshold(QIconDirInfo *self) {
  return self->threshold;
}

//  writes the data member short QIconDirInfo::threshold
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo9threshold(QIconDirInfo *self, short value) {
  self->threshold = value;
}

//  reads the data member short QIconDirInfo::scale
extern "C" Q_DECL_EXPORT
short ritual_get_12QIconDirInfo5scale(QIconDirInfo *self) {
  return self->scale;
}

//  writes the data member short QIconDirInfo::scale
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo5scale(QIconDirInfo *self, short value) {
  self->scale = value;
}

//  reads the data member Type QIconDirInfo::type
extern "C" Q_DECL_EXPORT
QIconDirInfo::Type ritual_get_12QIconDirInfo4type(QIconDirInfo *self) {
  return self->type;
}

//  writes the data member Type QIconDirInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo4type(
    QIconDirInfo *self,
    QIconDirInfo::Type value) {
  self->type = value;
}

//  reads the data member Context QIconDirInfo::context
extern "C" Q_DECL_EXPORT
QIconDirInfo::Context ritual_get_12QIconDirInfo7context(QIconDirInfo *self) {
  return self->context;
}

//  writes the data member Context QIconDirInfo::context
extern "C" Q_DECL_EXPORT
void ritual_set_12QIconDirInfo7context(
    QIconDirInfo *self,
    QIconDirInfo::Context value) {
  self->context = value;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of QIconDirInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIconDirInfo() {
  return new QMetaType(QMetaType::fromType<QIconDirInfo>());
}

//  the QMetaType of QList<QIconDirInfo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QIconDirInfo() {
  return new QMetaType(QMetaType::fromType<QList<QIconDirInfo>>());
}

//  the QMetaSequence of QList<QIconDirInfo>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QIconDirInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QIconDirInfo>>());
}

#endif  // !defined(QT_NO_ICON)
