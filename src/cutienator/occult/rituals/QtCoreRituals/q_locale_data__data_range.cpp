//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QString QLocaleData::DataRange::getData(const char16_t *table) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData9DataRange7getDataEPKDs(
    const QLocaleData::DataRange *self,
    const char16_t *table) {
  return new QString(self->getData(table));
}

//  QStringView QLocaleData::DataRange::viewData(const char16_t *table) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData9DataRange8viewDataEPKDs(
    const QLocaleData::DataRange *self,
    const char16_t *table) {
  return new QString(self->viewData(table).toString());
}

//  QString QLocaleData::DataRange::getListEntry(const char16_t *table,
//      qsizetype index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData9DataRange12getListEntryEPKDsx(
    const QLocaleData::DataRange *self,
    const char16_t *table,
    qsizetype index) {
  return new QString(self->getListEntry(table, index));
}

//  QStringView QLocaleData::DataRange::viewListEntry(const char16_t *table,
//      qsizetype index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData9DataRange13viewListEntryEPKDsx(
    const QLocaleData::DataRange *self,
    const char16_t *table,
    qsizetype index) {
  return new QString(self->viewListEntry(table, index).toString());
}

//  char32_t QLocaleData::DataRange::ucsFirst(const char16_t *table) const
extern "C" Q_DECL_EXPORT
char32_t ritual_ZNK11QLocaleData9DataRange8ucsFirstEPKDs(
    const QLocaleData::DataRange *self,
    const char16_t *table) {
  return self->ucsFirst(table);
}

//  const QChar *QLocaleData::DataRange::stringStart(const char16_t *table)
//      const
extern "C" Q_DECL_EXPORT
const QChar *ritual_ZNK11QLocaleData9DataRange11stringStartEPKDs(
    const QLocaleData::DataRange *self,
    const char16_t *table) {
  return self->stringStart(table);
}

//  qsizetype QLocaleData::DataRange::stringSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QLocaleData9DataRange10stringSizeEv(
    const QLocaleData::DataRange *self) {
  return self->stringSize();
}

//  DataRange QLocaleData::DataRange::listEntry(const char16_t *table,
//      qsizetype index) const
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZNK11QLocaleData9DataRange9listEntryEPKDsx(
    const QLocaleData::DataRange *self,
    const char16_t *table,
    qsizetype index) {
  return new QLocaleData::DataRange(self->listEntry(table, index));
}

//  QLocaleData::DataRange::~DataRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData9DataRangeD1Ev(QLocaleData::DataRange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLocaleData::DataRange::DataRange()
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZN11QLocaleData9DataRangeC1Ev() {
  return new QLocaleData::DataRange();
}

//  QLocaleData::DataRange::DataRange(const QLocaleData::DataRange &other)
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange *ritual_ZN11QLocaleData9DataRangeC1ERKS0_(
    const QLocaleData::DataRange *other) {
  return new QLocaleData::DataRange(*other);
}

//  reads the data member Index QLocaleData::DataRange::offset
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange::Index ritual_get_11QLocaleData9DataRange6offset(
    QLocaleData::DataRange *self) {
  return self->offset;
}

//  writes the data member Index QLocaleData::DataRange::offset
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData9DataRange6offset(
    QLocaleData::DataRange *self,
    QLocaleData::DataRange::Index value) {
  self->offset = value;
}

//  reads the data member Index QLocaleData::DataRange::size
extern "C" Q_DECL_EXPORT
QLocaleData::DataRange::Index ritual_get_11QLocaleData9DataRange4size(
    QLocaleData::DataRange *self) {
  return self->size;
}

//  writes the data member Index QLocaleData::DataRange::size
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData9DataRange4size(
    QLocaleData::DataRange *self,
    QLocaleData::DataRange::Index value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData::DataRange, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData_DataRange() {
  return new QMetaType(QMetaType::fromType<QLocaleData::DataRange>());
}
