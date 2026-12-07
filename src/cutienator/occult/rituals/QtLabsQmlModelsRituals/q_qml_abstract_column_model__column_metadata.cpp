//  Written by dev_tooling.RitualGenerator from the records of QtLabsQmlModel
//  s/6.12.0/QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/qtlabsqmlmodelsexports.h>
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/QtLabsQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlAbstractColumnModel::ColumnMetadata::ColumnMetadata()
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnMetadata *ritual_ZN23QQmlAbstractColumnModel14ColumnMetadataC1Ev() {
  return new QQmlAbstractColumnModel::ColumnMetadata();
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QList<QQmlAbstractColumnModel::ColumnMetadata>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlAbstractColumnModel::ColumnMetadata> *ritual_list_make_QQmlAbstractColumnModel__ColumnMetadata() {
  return new QList<QQmlAbstractColumnModel::ColumnMetadata>();
}

//  void QList<QQmlAbstractColumnModel::ColumnMetadata>::append(const
//      QQmlAbstractColumnModel::ColumnMetadata &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlAbstractColumnModel__ColumnMetadata(
    QList<QQmlAbstractColumnModel::ColumnMetadata> *self,
    const QQmlAbstractColumnModel::ColumnMetadata *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlAbstractColumnModel::ColumnMetadata>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlAbstractColumnModel__ColumnMetadata(
    const QList<QQmlAbstractColumnModel::ColumnMetadata> *self) {
  return self->size();
}

//  const QQmlAbstractColumnModel::ColumnMetadata
//      &QList<QQmlAbstractColumnModel::ColumnMetadata>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnMetadata *ritual_list_at_QQmlAbstractColumnModel__ColumnMetadata(
    const QList<QQmlAbstractColumnModel::ColumnMetadata> *self,
    long long index) {
  return new QQmlAbstractColumnModel::ColumnMetadata(self->at(index));
}

//  QList<QQmlAbstractColumnModel::ColumnMetadata>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlAbstractColumnModel__ColumnMetadata(
    QList<QQmlAbstractColumnModel::ColumnMetadata> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QQmlAbstractColumnModel::ColumnMetadata::~ColumnMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel14ColumnMetadataD1Ev(
    QQmlAbstractColumnModel::ColumnMetadata *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_table_model)

//  the QMetaType of QQmlAbstractColumnModel::ColumnMetadata, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAbstractColumnModel_ColumnMetadata() {
  return new QMetaType(QMetaType::fromType<QQmlAbstractColumnModel::ColumnMetadata>());
}

//  the QMetaType of QList<QQmlAbstractColumnModel::ColumnMetadata>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlAbstractColumnModel__ColumnMetadata() {
  return new QMetaType(QMetaType::fromType<QList<QQmlAbstractColumnModel::ColumnMetadata>>());
}

//  the QMetaSequence of QList<QQmlAbstractColumnModel::ColumnMetadata>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlAbstractColumnModel__ColumnMetadata() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlAbstractColumnModel::ColumnMetadata>>());
}

#endif  // QT_CONFIG(qml_table_model)
