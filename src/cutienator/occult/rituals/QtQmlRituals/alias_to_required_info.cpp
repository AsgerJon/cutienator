//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  AliasToRequiredInfo::~AliasToRequiredInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN19AliasToRequiredInfoD1Ev(AliasToRequiredInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  AliasToRequiredInfo::AliasToRequiredInfo()
extern "C" Q_DECL_EXPORT
AliasToRequiredInfo *ritual_ZN19AliasToRequiredInfoC1Ev() {
  return new AliasToRequiredInfo();
}

//  AliasToRequiredInfo::AliasToRequiredInfo(const AliasToRequiredInfo
//      &other)
extern "C" Q_DECL_EXPORT
AliasToRequiredInfo *ritual_ZN19AliasToRequiredInfoC1ERKS_(
    const AliasToRequiredInfo *other) {
  return new AliasToRequiredInfo(*other);
}

//  reads the data member QString AliasToRequiredInfo::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19AliasToRequiredInfo12propertyName(
    AliasToRequiredInfo *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString AliasToRequiredInfo::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_19AliasToRequiredInfo12propertyName(
    AliasToRequiredInfo *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member QUrl AliasToRequiredInfo::fileUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_19AliasToRequiredInfo7fileUrl(AliasToRequiredInfo *self) {
  return &self->fileUrl;
}

//  writes the data member QUrl AliasToRequiredInfo::fileUrl
extern "C" Q_DECL_EXPORT
void ritual_set_19AliasToRequiredInfo7fileUrl(
    AliasToRequiredInfo *self,
    const QUrl *value) {
  self->fileUrl = *value;
}

//  QList<AliasToRequiredInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<AliasToRequiredInfo> *ritual_list_make_AliasToRequiredInfo() {
  return new QList<AliasToRequiredInfo>();
}

//  void QList<AliasToRequiredInfo>::append(const AliasToRequiredInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_AliasToRequiredInfo(
    QList<AliasToRequiredInfo> *self,
    const AliasToRequiredInfo *element) {
  self->append(*element);
}

//  qsizetype QList<AliasToRequiredInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_AliasToRequiredInfo(
    const QList<AliasToRequiredInfo> *self) {
  return self->size();
}

//  const AliasToRequiredInfo &QList<AliasToRequiredInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
AliasToRequiredInfo *ritual_list_at_AliasToRequiredInfo(
    const QList<AliasToRequiredInfo> *self,
    long long index) {
  return new AliasToRequiredInfo(self->at(index));
}

//  QList<AliasToRequiredInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_AliasToRequiredInfo(QList<AliasToRequiredInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of AliasToRequiredInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_AliasToRequiredInfo() {
  return new QMetaType(QMetaType::fromType<AliasToRequiredInfo>());
}

//  the QMetaType of QList<AliasToRequiredInfo>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_AliasToRequiredInfo() {
  return new QMetaType(QMetaType::fromType<QList<AliasToRequiredInfo>>());
}

//  the QMetaSequence of QList<AliasToRequiredInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_AliasToRequiredInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<AliasToRequiredInfo>>());
}
