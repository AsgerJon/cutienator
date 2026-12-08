//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGles2::DeferredReleaseEntry::~DeferredReleaseEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles220DeferredReleaseEntryD1Ev(
    QRhiGles2::DeferredReleaseEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtCore/qlist.h>

//  QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry()
extern "C" Q_DECL_EXPORT
QRhiGles2::DeferredReleaseEntry *ritual_ZN9QRhiGles220DeferredReleaseEntryC1Ev() {
  return new QRhiGles2::DeferredReleaseEntry();
}

//  QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry(const
//      QRhiGles2::DeferredReleaseEntry &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::DeferredReleaseEntry *ritual_ZN9QRhiGles220DeferredReleaseEntryC1ERKS0_(
    const QRhiGles2::DeferredReleaseEntry *other) {
  return new QRhiGles2::DeferredReleaseEntry(*other);
}

//  reads the data member Type QRhiGles2::DeferredReleaseEntry::type
extern "C" Q_DECL_EXPORT
QRhiGles2::DeferredReleaseEntry::Type ritual_get_9QRhiGles220DeferredReleaseEntry4type(
    QRhiGles2::DeferredReleaseEntry *self) {
  return self->type;
}

//  writes the data member Type QRhiGles2::DeferredReleaseEntry::type
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles220DeferredReleaseEntry4type(
    QRhiGles2::DeferredReleaseEntry *self,
    QRhiGles2::DeferredReleaseEntry::Type value) {
  self->type = value;
}

//  QList<QRhiGles2::DeferredReleaseEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiGles2::DeferredReleaseEntry> *ritual_list_make_QRhiGles2__DeferredReleaseEntry() {
  return new QList<QRhiGles2::DeferredReleaseEntry>();
}

//  void QList<QRhiGles2::DeferredReleaseEntry>::append(const
//      QRhiGles2::DeferredReleaseEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiGles2__DeferredReleaseEntry(
    QList<QRhiGles2::DeferredReleaseEntry> *self,
    const QRhiGles2::DeferredReleaseEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QRhiGles2::DeferredReleaseEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiGles2__DeferredReleaseEntry(
    const QList<QRhiGles2::DeferredReleaseEntry> *self) {
  return self->size();
}

//  const QRhiGles2::DeferredReleaseEntry
//      &QList<QRhiGles2::DeferredReleaseEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiGles2::DeferredReleaseEntry *ritual_list_at_QRhiGles2__DeferredReleaseEntry(
    const QList<QRhiGles2::DeferredReleaseEntry> *self,
    long long index) {
  return new QRhiGles2::DeferredReleaseEntry(self->at(index));
}

//  QList<QRhiGles2::DeferredReleaseEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiGles2__DeferredReleaseEntry(
    QList<QRhiGles2::DeferredReleaseEntry> *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QRhiGles2::DeferredReleaseEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2_DeferredReleaseEntry() {
  return new QMetaType(QMetaType::fromType<QRhiGles2::DeferredReleaseEntry>());
}

//  the QMetaType of QList<QRhiGles2::DeferredReleaseEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiGles2__DeferredReleaseEntry() {
  return new QMetaType(QMetaType::fromType<QList<QRhiGles2::DeferredReleaseEntry>>());
}

//  the QMetaSequence of QList<QRhiGles2::DeferredReleaseEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiGles2__DeferredReleaseEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiGles2::DeferredReleaseEntry>>());
}

#endif  // QT_CONFIG(opengl)
