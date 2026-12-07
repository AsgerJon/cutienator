//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  qdesigner_internal::PropertySheetTranslatableData::PropertySheetTranslata
//      bleData(bool translatable, const QString &disambiguation, const
//      QString &comment)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetTranslatableData *ritual_ZN18qdesigner_internal29PropertySheetTranslatableDataC1EbRK7QStringS3_(
    bool translatable,
    const QString *disambiguation,
    const QString *comment) {
  return new qdesigner_internal::PropertySheetTranslatableData(
      translatable,
      *disambiguation,
      *comment);
}

//  bool qdesigner_internal::PropertySheetTranslatableData::translatable()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal29PropertySheetTranslatableData12translatableEv(
    const qdesigner_internal::PropertySheetTranslatableData *self) {
  return self->translatable();
}

//  void
//      qdesigner_internal::PropertySheetTranslatableData::setTranslatable(bo
//      ol translatable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29PropertySheetTranslatableData15setTranslatableEb(
    qdesigner_internal::PropertySheetTranslatableData *self,
    bool translatable) {
  self->setTranslatable(translatable);
}

//  QString
//      qdesigner_internal::PropertySheetTranslatableData::disambiguation()
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal29PropertySheetTranslatableData14disambiguationEv(
    const qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->disambiguation());
}

//  void qdesigner_internal::PropertySheetTranslatableData::setDisambiguation
//      (const QString &d)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29PropertySheetTranslatableData17setDisambiguationERK7QString(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *d) {
  self->setDisambiguation(*d);
}

//  QString qdesigner_internal::PropertySheetTranslatableData::comment()
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal29PropertySheetTranslatableData7commentEv(
    const qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->comment());
}

//  void qdesigner_internal::PropertySheetTranslatableData::setComment(const
//      QString &comment)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29PropertySheetTranslatableData10setCommentERK7QString(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *comment) {
  self->setComment(*comment);
}

//  QString qdesigner_internal::PropertySheetTranslatableData::id() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal29PropertySheetTranslatableData2idEv(
    const qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->id());
}

//  void qdesigner_internal::PropertySheetTranslatableData::setId(const
//      QString &id)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29PropertySheetTranslatableData5setIdERK7QString(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *id) {
  self->setId(*id);
}

//  bool operator==(const PropertySheetTranslatableData &lhs, const
//      PropertySheetTranslatableData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_29PropertySheetTranslatableDataES2_(
    const qdesigner_internal::PropertySheetTranslatableData *lhs,
    const qdesigner_internal::PropertySheetTranslatableData *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const PropertySheetTranslatableData &lhs, const
//      PropertySheetTranslatableData &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_29PropertySheetTranslatableDataES2_(
    const qdesigner_internal::PropertySheetTranslatableData *lhs,
    const qdesigner_internal::PropertySheetTranslatableData *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::PropertySheetTranslatableData::~PropertySheetTranslat
//      ableData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal29PropertySheetTranslatableDataD1Ev(
    qdesigner_internal::PropertySheetTranslatableData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::PropertySheetTranslatableData::PropertySheetTranslata
//      bleData(const qdesigner_internal::PropertySheetTranslatableData
//      &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetTranslatableData *ritual_ZN18qdesigner_internal29PropertySheetTranslatableDataC1ERKS0_(
    const qdesigner_internal::PropertySheetTranslatableData *other) {
  return new qdesigner_internal::PropertySheetTranslatableData(*other);
}

//  reads the data member bool
//      qdesigner_internal::PropertySheetTranslatableData::m_translatable
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal29PropertySheetTranslatableData14m_translatable(
    qdesigner_internal::PropertySheetTranslatableData *self) {
  return self->m_translatable;
}

//  writes the data member bool
//      qdesigner_internal::PropertySheetTranslatableData::m_translatable
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal29PropertySheetTranslatableData14m_translatable(
    qdesigner_internal::PropertySheetTranslatableData *self,
    bool value) {
  self->m_translatable = value;
}

//  reads the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_disambiguation
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal29PropertySheetTranslatableData16m_disambiguation(
    qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->m_disambiguation);
}

//  writes the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_disambiguation
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal29PropertySheetTranslatableData16m_disambiguation(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *value) {
  self->m_disambiguation = *value;
}

//  reads the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal29PropertySheetTranslatableData9m_comment(
    qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->m_comment);
}

//  writes the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_comment
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal29PropertySheetTranslatableData9m_comment(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *value) {
  self->m_comment = *value;
}

//  reads the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_id
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal29PropertySheetTranslatableData4m_id(
    qdesigner_internal::PropertySheetTranslatableData *self) {
  return new QString(self->m_id);
}

//  writes the data member QString
//      qdesigner_internal::PropertySheetTranslatableData::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal29PropertySheetTranslatableData4m_id(
    qdesigner_internal::PropertySheetTranslatableData *self,
    const QString *value) {
  self->m_id = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::PropertySheetTranslatableData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_PropertySheetTranslatableData() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::PropertySheetTranslatableData>());
}
