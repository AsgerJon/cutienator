//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_ZN28QRhiTextureUploadDescriptionC1Ev() {
  return new QRhiTextureUploadDescription();
}

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
//      QRhiTextureUploadEntry &entry)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_ZN28QRhiTextureUploadDescriptionC1ERK22QRhiTextureUploadEntry(
    const QRhiTextureUploadEntry *entry) {
  return new QRhiTextureUploadDescription(*entry);
}

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription(std::initializ
//      er_list<QRhiTextureUploadEntry> list)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_ZN28QRhiTextureUploadDescriptionC1ESt16initializer_listI22QRhiTextureUploadEntryE(
    const std::initializer_list<QRhiTextureUploadEntry> *list) {
  return new QRhiTextureUploadDescription(*list);
}

//  void QRhiTextureUploadDescription::setEntries(std::initializer_list<QRhiT
//      extureUploadEntry> list)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QRhiTextureUploadDescription10setEntriesESt16initializer_listI22QRhiTextureUploadEntryE(
    QRhiTextureUploadDescription *self,
    const std::initializer_list<QRhiTextureUploadEntry> *list) {
  self->setEntries(*list);
}

//  const QRhiTextureUploadEntry
//      *QRhiTextureUploadDescription::cbeginEntries() const
extern "C" Q_DECL_EXPORT
const QRhiTextureUploadEntry *ritual_ZNK28QRhiTextureUploadDescription13cbeginEntriesEv(
    const QRhiTextureUploadDescription *self) {
  return self->cbeginEntries();
}

//  const QRhiTextureUploadEntry *QRhiTextureUploadDescription::cendEntries()
//      const
extern "C" Q_DECL_EXPORT
const QRhiTextureUploadEntry *ritual_ZNK28QRhiTextureUploadDescription11cendEntriesEv(
    const QRhiTextureUploadDescription *self) {
  return self->cendEntries();
}

//  const QRhiTextureUploadEntry
//      *QRhiTextureUploadDescription::entryAt(qsizetype index) const
extern "C" Q_DECL_EXPORT
const QRhiTextureUploadEntry *ritual_ZNK28QRhiTextureUploadDescription7entryAtEx(
    const QRhiTextureUploadDescription *self,
    qsizetype index) {
  return self->entryAt(index);
}

//  qsizetype QRhiTextureUploadDescription::entryCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK28QRhiTextureUploadDescription10entryCountEv(
    const QRhiTextureUploadDescription *self) {
  return self->entryCount();
}

//  QRhiTextureUploadDescription::~QRhiTextureUploadDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QRhiTextureUploadDescriptionD1Ev(
    QRhiTextureUploadDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTextureUploadDescription::QRhiTextureUploadDescription(const
//      QRhiTextureUploadDescription &other)
extern "C" Q_DECL_EXPORT
QRhiTextureUploadDescription *ritual_ZN28QRhiTextureUploadDescriptionC1ERKS_(
    const QRhiTextureUploadDescription *other) {
  return new QRhiTextureUploadDescription(*other);
}
