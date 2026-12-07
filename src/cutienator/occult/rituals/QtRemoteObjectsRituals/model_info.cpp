//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qremoteobjectsource.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtRemoteObjects/qremoteobjectsource.h>

//  ModelInfo::~ModelInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN9ModelInfoD1Ev(ModelInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  ModelInfo::ModelInfo()
extern "C" Q_DECL_EXPORT
ModelInfo *ritual_ZN9ModelInfoC1Ev() {
  return new ModelInfo();
}

//  ModelInfo::ModelInfo(const ModelInfo &other)
extern "C" Q_DECL_EXPORT
ModelInfo *ritual_ZN9ModelInfoC1ERKS_(const ModelInfo *other) {
  return new ModelInfo(*other);
}

//  reads the data member QAbstractItemModel * ModelInfo::ptr
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_9ModelInfo3ptr(ModelInfo *self) {
  return self->ptr;
}

//  writes the data member QAbstractItemModel * ModelInfo::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_9ModelInfo3ptr(ModelInfo *self, QAbstractItemModel *value) {
  self->ptr = value;
}

//  reads the data member QString ModelInfo::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_9ModelInfo4name(ModelInfo *self) {
  return new QString(self->name);
}

//  writes the data member QString ModelInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_9ModelInfo4name(ModelInfo *self, const QString *value) {
  self->name = *value;
}

//  reads the data member QByteArray ModelInfo::roles
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_9ModelInfo5roles(ModelInfo *self) {
  return &self->roles;
}

//  writes the data member QByteArray ModelInfo::roles
extern "C" Q_DECL_EXPORT
void ritual_set_9ModelInfo5roles(ModelInfo *self, const QByteArray *value) {
  self->roles = *value;
}

//  QList<ModelInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<ModelInfo> *ritual_list_make_ModelInfo() {
  return new QList<ModelInfo>();
}

//  void QList<ModelInfo>::append(const ModelInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_ModelInfo(
    QList<ModelInfo> *self,
    const ModelInfo *element) {
  self->append(*element);
}

//  qsizetype QList<ModelInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_ModelInfo(const QList<ModelInfo> *self) {
  return self->size();
}

//  const ModelInfo &QList<ModelInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
ModelInfo *ritual_list_at_ModelInfo(
    const QList<ModelInfo> *self,
    long long index) {
  return new ModelInfo(self->at(index));
}

//  QList<ModelInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_ModelInfo(QList<ModelInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of ModelInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ModelInfo() {
  return new QMetaType(QMetaType::fromType<ModelInfo>());
}

//  the QMetaType of QList<ModelInfo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_ModelInfo() {
  return new QMetaType(QMetaType::fromType<QList<ModelInfo>>());
}

//  the QMetaSequence of QList<ModelInfo>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_ModelInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<ModelInfo>>());
}
