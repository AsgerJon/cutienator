//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_rhi_set_upload_entries.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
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

//  QRhiTextureUploadDescription::setEntries<InputIterator>(first, last),
//  written by hand on 2026-12-06. Python hands the addresses of the objects
//  of one iterable and their count; Qt's template runs over copies made
//  here and copies each into Qt's own container, so Python keeps its own.
//  The copies are made first: Qt's template empties its container before
//  it reads, and an object handed over may live in that very container,
//  as one that 'entryAt' gave.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_upload_entries(
    QRhiTextureUploadDescription *self,
    const QRhiTextureUploadEntry *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiTextureUploadEntry, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  self->setEntries(copies.cbegin(), copies.cend());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureUploadDescription, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureUploadDescription() {
  return new QMetaType(QMetaType::fromType<QRhiTextureUploadDescription>());
}
