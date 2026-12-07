//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now also asks
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h'
//  does: 'qrhivulkan_p.h' needs 'vulkan/vulkan.h' of Vulkan, outside
//  Qt, which a machine may lack although its Qt has Vulkan. Kept as it
//  is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkan::DeferredReleaseEntry::~DeferredReleaseEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QRhiVulkan20DeferredReleaseEntryD1Ev(
    QRhiVulkan::DeferredReleaseEntry *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtCore/qlist.h>

//  QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry()
extern "C" Q_DECL_EXPORT
QRhiVulkan::DeferredReleaseEntry *ritual_ZN10QRhiVulkan20DeferredReleaseEntryC1Ev() {
  return new QRhiVulkan::DeferredReleaseEntry();
}

//  QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry(const
//      QRhiVulkan::DeferredReleaseEntry &other)
extern "C" Q_DECL_EXPORT
QRhiVulkan::DeferredReleaseEntry *ritual_ZN10QRhiVulkan20DeferredReleaseEntryC1ERKS0_(
    const QRhiVulkan::DeferredReleaseEntry *other) {
  return new QRhiVulkan::DeferredReleaseEntry(*other);
}

//  reads the data member Type QRhiVulkan::DeferredReleaseEntry::type
extern "C" Q_DECL_EXPORT
QRhiVulkan::DeferredReleaseEntry::Type ritual_get_10QRhiVulkan20DeferredReleaseEntry4type(
    QRhiVulkan::DeferredReleaseEntry *self) {
  return self->type;
}

//  writes the data member Type QRhiVulkan::DeferredReleaseEntry::type
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan20DeferredReleaseEntry4type(
    QRhiVulkan::DeferredReleaseEntry *self,
    QRhiVulkan::DeferredReleaseEntry::Type value) {
  self->type = value;
}

//  reads the data member int
//      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_10QRhiVulkan20DeferredReleaseEntry19lastActiveFrameSlot(
    QRhiVulkan::DeferredReleaseEntry *self) {
  return self->lastActiveFrameSlot;
}

//  writes the data member int
//      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_10QRhiVulkan20DeferredReleaseEntry19lastActiveFrameSlot(
    QRhiVulkan::DeferredReleaseEntry *self,
    int value) {
  self->lastActiveFrameSlot = value;
}

//  QList<QRhiVulkan::DeferredReleaseEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiVulkan::DeferredReleaseEntry> *ritual_list_make_QRhiVulkan__DeferredReleaseEntry() {
  return new QList<QRhiVulkan::DeferredReleaseEntry>();
}

//  void QList<QRhiVulkan::DeferredReleaseEntry>::append(const
//      QRhiVulkan::DeferredReleaseEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiVulkan__DeferredReleaseEntry(
    QList<QRhiVulkan::DeferredReleaseEntry> *self,
    const QRhiVulkan::DeferredReleaseEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QRhiVulkan::DeferredReleaseEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiVulkan__DeferredReleaseEntry(
    const QList<QRhiVulkan::DeferredReleaseEntry> *self) {
  return self->size();
}

//  const QRhiVulkan::DeferredReleaseEntry
//      &QList<QRhiVulkan::DeferredReleaseEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiVulkan::DeferredReleaseEntry *ritual_list_at_QRhiVulkan__DeferredReleaseEntry(
    const QList<QRhiVulkan::DeferredReleaseEntry> *self,
    long long index) {
  return new QRhiVulkan::DeferredReleaseEntry(self->at(index));
}

//  QList<QRhiVulkan::DeferredReleaseEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiVulkan__DeferredReleaseEntry(
    QList<QRhiVulkan::DeferredReleaseEntry> *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QRhiVulkan::DeferredReleaseEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkan_DeferredReleaseEntry() {
  return new QMetaType(QMetaType::fromType<QRhiVulkan::DeferredReleaseEntry>());
}

//  the QMetaType of QList<QRhiVulkan::DeferredReleaseEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiVulkan__DeferredReleaseEntry() {
  return new QMetaType(QMetaType::fromType<QList<QRhiVulkan::DeferredReleaseEntry>>());
}

//  the QMetaSequence of QList<QRhiVulkan::DeferredReleaseEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiVulkan__DeferredReleaseEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiVulkan::DeferredReleaseEntry>>());
}

#endif  // QT_CONFIG(vulkan)
